"""The tables, as versioned SQL. One file lists them (spec 6.5).

A change to the tables is a new version here, never an edit of an old
one, so an existing data folder is brought forward step by step.
Each stage makes only the tables it uses (spec 15.6).
"""

VERSION = 16

MIGRATIONS = {
    1: """
CREATE TABLE schema_version (
    version INTEGER NOT NULL
);
INSERT INTO schema_version (version) VALUES (1);

-- The one user. The CHECK keeps it to one row (spec 7.1).
-- password_generation goes up at every change or reset, so a login made
-- under an older password ends even when the reset ran in another process.
CREATE TABLE app_user (
    id INTEGER PRIMARY KEY CHECK (id = 1),
    title TEXT NOT NULL,
    name TEXT NOT NULL,
    password_hash TEXT NOT NULL,
    password_generation INTEGER NOT NULL DEFAULT 1,
    created_at TEXT NOT NULL
);

-- The audit log only ever grows. The triggers make that true by
-- construction, not by discipline (spec 15.6).
CREATE TABLE audit_log (
    id INTEGER PRIMARY KEY,
    at TEXT NOT NULL,
    event TEXT NOT NULL,
    detail TEXT
);
CREATE TRIGGER audit_log_never_changed BEFORE UPDATE ON audit_log
BEGIN
    SELECT RAISE(ABORT, 'an audit line is never changed');
END;
CREATE TRIGGER audit_log_never_removed BEFORE DELETE ON audit_log
BEGIN
    SELECT RAISE(ABORT, 'an audit line is never removed');
END;

-- The first-run steps done so far, so the app resumes at the first step
-- not done (spec 15.6). The user step is done when app_user has its row.
CREATE TABLE first_run (
    step TEXT PRIMARY KEY,
    done_at TEXT NOT NULL
);
""",
    # The record of every model call (spec 15.7; 6.5; V1_LESSONS 3.12,
    # 3.13). Written by the door itself, so no call can skip it. It holds
    # what the patient said, so it lives in the data folder only. Stage 6
    # ties each row to its consultation.
    2: """
CREATE TABLE model_call (
    id INTEGER PRIMARY KEY,
    at TEXT NOT NULL,
    job TEXT NOT NULL,
    engine TEXT NOT NULL,
    engine_version TEXT,
    model_tag TEXT NOT NULL,
    model_digest TEXT,
    prompt_sha256 TEXT NOT NULL,
    request TEXT NOT NULL,
    reply TEXT,
    prompt_tokens INTEGER,
    output_tokens INTEGER,
    wall_ms INTEGER NOT NULL,
    total_ms INTEGER,
    load_ms INTEGER,
    read_ms INTEGER,
    write_ms INTEGER,
    outcome TEXT NOT NULL,
    detail TEXT
);
""",
    # The stored results of the speech self-test (spec 15.9; D46), one row
    # per run; This machine reads the last. detail is JSON: the words heard
    # live and at Stop, the delays, the seconds, what the rule refused, the
    # raw segments and the stamp.
    3: """
CREATE TABLE speech_self_test (
    id INTEGER PRIMARY KEY,
    at TEXT NOT NULL,
    choice TEXT NOT NULL,
    passed INTEGER NOT NULL,
    detail TEXT NOT NULL
);
""",
    # Stage 6a (spec 15.10, The record; 6.3): the patient, the consultation,
    # the live lines as shown, the lines at Stop as the choice gave them and
    # as they stand after the label check, each pass as settled, and every
    # warning the gate raised. model_call rows are tied to their
    # consultation. Every row holds what the patient said, so the tables
    # live in the data folder only.
    4: """
CREATE TABLE patient (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    date_of_birth TEXT NOT NULL,
    sex TEXT NOT NULL CHECK (sex IN ('F', 'M')),
    created_at TEXT NOT NULL
);

CREATE TABLE consultation (
    id INTEGER PRIMARY KEY,
    patient_id INTEGER NOT NULL REFERENCES patient(id),
    started_at TEXT NOT NULL,
    stopped_at TEXT,
    final_at TEXT,
    intended_minutes INTEGER NOT NULL,
    speech_choice TEXT NOT NULL,
    speech_stamp TEXT,
    engine TEXT NOT NULL,
    engine_version TEXT,
    model_tag TEXT NOT NULL,
    model_digest TEXT,
    echo_cancellation INTEGER,
    noise_suppression INTEGER,
    auto_gain INTEGER,
    sample_rate INTEGER,
    speakers_given INTEGER NOT NULL,
    doctor_speaker TEXT,
    recording_file TEXT,
    loudness TEXT,
    stop_raw TEXT,
    state TEXT NOT NULL CHECK (state IN ('live', 'stopping', 'final')),
    stop_stage TEXT,
    speech_failure TEXT
);

CREATE TABLE live_line (
    id INTEGER PRIMARY KEY,
    consultation_id INTEGER NOT NULL REFERENCES consultation(id),
    n INTEGER NOT NULL,
    line_id INTEGER,
    speaker TEXT,
    start_s REAL NOT NULL,
    end_s REAL NOT NULL,
    text TEXT NOT NULL,
    confidence REAL,
    refused INTEGER NOT NULL,
    shown_at_s REAL NOT NULL
);

CREATE TABLE transcript_line (
    id INTEGER PRIMARY KEY,
    consultation_id INTEGER NOT NULL REFERENCES consultation(id),
    n INTEGER,
    line_id INTEGER,
    start_s REAL NOT NULL,
    end_s REAL NOT NULL,
    text TEXT NOT NULL,
    confidence REAL,
    raw_speaker TEXT,
    label TEXT NOT NULL CHECK (label IN ('doctor', 'patient', 'unsure')),
    changed_by_check INTEGER NOT NULL,
    revised_by_service INTEGER NOT NULL,
    unsure INTEGER NOT NULL,
    refused INTEGER NOT NULL
);

CREATE TABLE cds_pass (
    id INTEGER PRIMARY KEY,
    consultation_id INTEGER NOT NULL REFERENCES consultation(id),
    n INTEGER NOT NULL,
    at TEXT NOT NULL,
    transcript TEXT NOT NULL,
    alarm_call_id INTEGER REFERENCES model_call(id),
    assessment_call_id INTEGER REFERENCES model_call(id),
    result TEXT NOT NULL,
    shown INTEGER NOT NULL
);

CREATE TABLE warning (
    id INTEGER PRIMARY KEY,
    consultation_id INTEGER NOT NULL REFERENCES consultation(id),
    kind TEXT NOT NULL,
    start_s REAL,
    end_s REAL,
    line_n INTEGER,
    detail TEXT
);

ALTER TABLE model_call ADD COLUMN consultation_id INTEGER REFERENCES consultation(id);
""",
    # Stage 6b (spec 15.10, The record; rulings 8 and 11; R2, R20): the note
    # drafts, each with its stamp, its prompt hash, its entries with their
    # line numbers, its citation count and whether it was refused; the
    # doctor's edits to entries, words and labels; the approval and the
    # refusal; the earlier draft kept at draft again (the latest n is the
    # page's). A line's label set by the doctor is marked.
    5: """
CREATE TABLE note_draft (
    id INTEGER PRIMARY KEY,
    consultation_id INTEGER NOT NULL REFERENCES consultation(id),
    n INTEGER NOT NULL,
    at TEXT NOT NULL,
    asked_by TEXT NOT NULL CHECK (asked_by IN ('stop', 'draft', 'again')),
    call_id INTEGER REFERENCES model_call(id),
    engine TEXT NOT NULL,
    engine_version TEXT,
    model_tag TEXT NOT NULL,
    model_digest TEXT,
    prompt_sha256 TEXT NOT NULL,
    transcript TEXT NOT NULL,
    last_edit_id INTEGER,
    reasoning TEXT,
    entries_total INTEGER NOT NULL,
    entries_cited INTEGER NOT NULL,
    refused INTEGER NOT NULL,
    failure TEXT,
    wall_ms INTEGER NOT NULL
);

CREATE TABLE note_entry (
    id INTEGER PRIMARY KEY,
    draft_id INTEGER NOT NULL REFERENCES note_draft(id),
    section TEXT NOT NULL CHECK (section IN ('subjective', 'objective', 'assessment', 'plan')),
    position INTEGER NOT NULL,
    model_text TEXT NOT NULL,
    text TEXT NOT NULL,
    turns TEXT NOT NULL,
    lines TEXT NOT NULL,
    uncited INTEGER NOT NULL
);

CREATE TABLE note_edit (
    id INTEGER PRIMARY KEY,
    entry_id INTEGER NOT NULL REFERENCES note_entry(id),
    at TEXT NOT NULL,
    text_before TEXT NOT NULL,
    text_after TEXT NOT NULL
);

CREATE TABLE transcript_edit (
    id INTEGER PRIMARY KEY,
    consultation_id INTEGER NOT NULL REFERENCES consultation(id),
    at TEXT NOT NULL,
    kind TEXT NOT NULL CHECK (kind IN ('words', 'label', 'undo', 'swap')),
    line_n INTEGER,
    before TEXT,
    after TEXT
);

CREATE TABLE note_approval (
    id INTEGER PRIMARY KEY,
    consultation_id INTEGER NOT NULL UNIQUE REFERENCES consultation(id),
    draft_id INTEGER NOT NULL REFERENCES note_draft(id),
    at TEXT NOT NULL,
    text TEXT NOT NULL
);

CREATE TABLE note_refusal (
    id INTEGER PRIMARY KEY,
    consultation_id INTEGER NOT NULL REFERENCES consultation(id),
    draft_id INTEGER NOT NULL REFERENCES note_draft(id),
    at TEXT NOT NULL
);

ALTER TABLE transcript_line ADD COLUMN set_by_doctor INTEGER NOT NULL DEFAULT 0;
""",
    # Stage 7a (spec 15.11, The record; rulings 2, 3, 7 and 8; 7.3 rule 4):
    # every change to a patient's details with what stood before; on the
    # consultation the three details it ran with (copied at Start, so an
    # earlier consultation is never rewritten), the switch's setting, the
    # numbers of the earlier notes shown at Start, the recording's format,
    # a failed conversion's reason and the date the audio went; the sweep's
    # deletions; and the first setting a page can change. A version 5
    # folder comes forward with every row, the details filled from the
    # patient as it stands.
    6: """
CREATE TABLE patient_change (
    id INTEGER PRIMARY KEY,
    patient_id INTEGER NOT NULL REFERENCES patient(id),
    field TEXT NOT NULL CHECK (field IN ('name', 'date_of_birth', 'sex')),
    before TEXT NOT NULL,
    after TEXT NOT NULL,
    at TEXT NOT NULL,
    by_whom TEXT NOT NULL
);

ALTER TABLE consultation ADD COLUMN patient_name TEXT;
ALTER TABLE consultation ADD COLUMN patient_date_of_birth TEXT;
ALTER TABLE consultation ADD COLUMN patient_sex TEXT;
ALTER TABLE consultation ADD COLUMN earlier_notes_shown INTEGER;
ALTER TABLE consultation ADD COLUMN earlier_notes TEXT;
ALTER TABLE consultation ADD COLUMN recording_format TEXT CHECK (recording_format IN ('wav', 'opus'));
ALTER TABLE consultation ADD COLUMN conversion_failure TEXT;
ALTER TABLE consultation ADD COLUMN audio_deleted_at TEXT;
UPDATE consultation SET
    patient_name = (SELECT name FROM patient WHERE patient.id = consultation.patient_id),
    patient_date_of_birth = (SELECT date_of_birth FROM patient WHERE patient.id = consultation.patient_id),
    patient_sex = (SELECT sex FROM patient WHERE patient.id = consultation.patient_id);
UPDATE consultation SET recording_format = 'wav' WHERE recording_file IS NOT NULL;

CREATE TABLE audio_deletion (
    id INTEGER PRIMARY KEY,
    at TEXT NOT NULL,
    consultation_ids TEXT NOT NULL,
    files INTEGER NOT NULL,
    bytes INTEGER NOT NULL
);

CREATE TABLE setting (
    name TEXT PRIMARY KEY,
    value TEXT NOT NULL,
    changed_at TEXT NOT NULL
);
""",

    # Stage 8a (spec 15.12, The record; rulings 1, 2, 4 and 11; R2, R5,
    # R20): the referral list made from an approved note, once; its items
    # in three kinds; each letter with its stamp, the note lines it was
    # sent, the body as the model gave it and as the check left it, the
    # four counts and whether it was refused; the doctor's paragraph
    # edits; the approval, once per letter. A version 6 folder comes
    # forward with every row; these tables start empty.
    7: """
CREATE TABLE referral_list (
    id INTEGER PRIMARY KEY,
    consultation_id INTEGER NOT NULL REFERENCES consultation(id),
    approval_id INTEGER NOT NULL UNIQUE REFERENCES note_approval(id),
    at TEXT NOT NULL,
    call_id INTEGER REFERENCES model_call(id),
    note_lines TEXT NOT NULL,
    reasoning TEXT,
    failure TEXT,
    wall_ms INTEGER NOT NULL
);

CREATE TABLE referral_item (
    id INTEGER PRIMARY KEY,
    consultation_id INTEGER NOT NULL REFERENCES consultation(id),
    list_id INTEGER REFERENCES referral_list(id),
    kind TEXT NOT NULL CHECK (kind IN ('stated', 'suggested', 'named')),
    specialty TEXT NOT NULL,
    title TEXT NOT NULL,
    reason TEXT,
    urgency TEXT CHECK (urgency IN ('urgent', 'routine')),
    note_lines TEXT NOT NULL,
    call_id INTEGER REFERENCES model_call(id),
    position INTEGER NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE letter (
    id INTEGER PRIMARY KEY,
    consultation_id INTEGER NOT NULL REFERENCES consultation(id),
    item_id INTEGER NOT NULL REFERENCES referral_item(id),
    n INTEGER NOT NULL,
    at TEXT NOT NULL,
    call_id INTEGER REFERENCES model_call(id),
    engine TEXT NOT NULL,
    engine_version TEXT,
    model_tag TEXT NOT NULL,
    model_digest TEXT,
    prompt_sha256 TEXT NOT NULL,
    note_lines TEXT NOT NULL,
    reasoning TEXT,
    model_body TEXT,
    body TEXT,
    check_detail TEXT,
    sentences_total INTEGER NOT NULL,
    sentences_grounded INTEGER NOT NULL,
    placeholders INTEGER NOT NULL,
    expectations_dropped INTEGER NOT NULL,
    refused INTEGER NOT NULL,
    failure TEXT,
    wall_ms INTEGER NOT NULL,
    doctor_refused_at TEXT
);

CREATE TABLE letter_edit (
    id INTEGER PRIMARY KEY,
    letter_id INTEGER NOT NULL REFERENCES letter(id),
    paragraph INTEGER NOT NULL,
    at TEXT NOT NULL,
    text_before TEXT NOT NULL,
    text_after TEXT NOT NULL
);

CREATE TABLE letter_approval (
    id INTEGER PRIMARY KEY,
    letter_id INTEGER NOT NULL UNIQUE REFERENCES letter(id),
    at TEXT NOT NULL,
    text TEXT NOT NULL
);
""",

    # Stage 8b (spec 15.12, The passages and the search; rulings 5, 6 and
    # 11; ruling 25 of 15.9; R2, R3, R20): the corpus the doctor loads, each
    # source with its title, publisher, file, hash, the statement ticked
    # and the model that built its passages; each passage with its heading
    # trail, its text and its vector as bytes; and each guideline search of
    # a live consultation with the passages sent, the outcome, the summary
    # and the seconds. A version 7 folder comes forward with every row;
    # these tables start empty: the corpus ships empty (ruling 5).
    8: """
CREATE TABLE guideline_source (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    publisher TEXT NOT NULL,
    file_name TEXT NOT NULL,
    kind TEXT NOT NULL CHECK (kind IN ('html', 'pdf', 'text')),
    sha256 TEXT NOT NULL,
    bytes INTEGER NOT NULL,
    added_at TEXT NOT NULL,
    added_by TEXT NOT NULL CHECK (added_by IN ('page', 'command')),
    statement_accepted INTEGER NOT NULL CHECK (statement_accepted = 1),
    passage_count INTEGER NOT NULL,
    model TEXT NOT NULL,
    removed_at TEXT
);

CREATE TABLE guideline_passage (
    id INTEGER PRIMARY KEY,
    source_id INTEGER NOT NULL REFERENCES guideline_source(id),
    position INTEGER NOT NULL,
    trail TEXT NOT NULL,
    text TEXT NOT NULL,
    words INTEGER NOT NULL,
    vector BLOB NOT NULL,
    model TEXT NOT NULL
);

CREATE TABLE guideline_answer (
    id INTEGER PRIMARY KEY,
    consultation_id INTEGER NOT NULL REFERENCES consultation(id),
    pass_n INTEGER NOT NULL,
    at TEXT NOT NULL,
    names TEXT NOT NULL,
    query TEXT NOT NULL,
    passages TEXT NOT NULL,
    candidates INTEGER NOT NULL,
    top_similarity REAL,
    floor REAL NOT NULL,
    reranker_ran INTEGER NOT NULL,
    outcome TEXT NOT NULL CHECK (outcome IN ('covered', 'not_covered', 'below_floor', 'no_citation', 'failed')),
    call_id INTEGER REFERENCES model_call(id),
    covered INTEGER,
    summary TEXT,
    passages_cited TEXT,
    invalid_cites INTEGER NOT NULL DEFAULT 0,
    failure TEXT,
    search_ms INTEGER NOT NULL,
    wall_ms INTEGER NOT NULL,
    shown INTEGER NOT NULL
);
""",
    # Step 6c (spec 15.10, rulings 18 to 24 and the details of the step: The
    # record; 15.9 rulings 37 and 39): each run of the who-spoke check with
    # how it ended, its calls, and the two counts of ruling 24; each line a
    # run changed, with its label before and after, so Undo puts back what
    # stood; the drug-name call of Stop and each mark it left, with the
    # drug the model named, which no page the doctor works on shows. The
    # transcript's edits gain the kind check: SQLite cannot change a CHECK
    # in place, so the table is made again with every row and its id. A
    # version 8 folder comes forward with every row; a check that ran at
    # Stop is written as a run, answered when its call was read and no
    # refusal stands (the old rule took no reply with a line named twice or
    # a number off the page, so both counts are 0), and each line still
    # marked gets its change row, the label before being the answer's.
    9: """
CREATE TABLE speaker_check (
    id INTEGER PRIMARY KEY,
    consultation_id INTEGER NOT NULL REFERENCES consultation(id),
    asked_at TEXT NOT NULL,
    ended_at TEXT,
    outcome TEXT NOT NULL CHECK (outcome IN ('running', 'answered', 'failed', 'refused')),
    reason TEXT,
    parts INTEGER NOT NULL,
    joined_lines INTEGER NOT NULL,
    call_ids TEXT NOT NULL DEFAULT '[]',
    changed INTEGER NOT NULL DEFAULT 0,
    no_first_reading INTEGER NOT NULL DEFAULT 0,
    named_twice INTEGER,
    dropped INTEGER,
    at_stop INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE speaker_check_change (
    id INTEGER PRIMARY KEY,
    check_id INTEGER NOT NULL REFERENCES speaker_check(id),
    line_n INTEGER NOT NULL,
    label_before TEXT NOT NULL CHECK (label_before IN ('doctor', 'patient', 'unsure')),
    label_after TEXT NOT NULL CHECK (label_after IN ('doctor', 'patient', 'unsure')),
    undone_at TEXT
);

CREATE TABLE drug_name_call (
    id INTEGER PRIMARY KEY,
    consultation_id INTEGER NOT NULL UNIQUE REFERENCES consultation(id),
    call_id INTEGER REFERENCES model_call(id),
    at TEXT NOT NULL,
    outcome TEXT NOT NULL CHECK (outcome IN ('answered', 'failed')),
    reason TEXT,
    kept INTEGER NOT NULL,
    dropped INTEGER NOT NULL
);

CREATE TABLE drug_mark (
    id INTEGER PRIMARY KEY,
    consultation_id INTEGER NOT NULL REFERENCES consultation(id),
    drug_name_call_id INTEGER NOT NULL REFERENCES drug_name_call(id),
    joined_line INTEGER NOT NULL,
    heard TEXT NOT NULL,
    meant TEXT NOT NULL,
    page_lines TEXT NOT NULL,
    places TEXT NOT NULL,
    first_line INTEGER NOT NULL,
    cleared_at TEXT
);

CREATE TABLE transcript_edit_9 (
    id INTEGER PRIMARY KEY,
    consultation_id INTEGER NOT NULL REFERENCES consultation(id),
    at TEXT NOT NULL,
    kind TEXT NOT NULL CHECK (kind IN ('words', 'label', 'undo', 'swap', 'check')),
    line_n INTEGER,
    before TEXT,
    after TEXT
);
INSERT INTO transcript_edit_9 (id, consultation_id, at, kind, line_n, before, after)
    SELECT id, consultation_id, at, kind, line_n, before, after FROM transcript_edit;
DROP TABLE transcript_edit;
ALTER TABLE transcript_edit_9 RENAME TO transcript_edit;

INSERT INTO speaker_check (consultation_id, asked_at, ended_at, outcome, reason, parts, joined_lines, call_ids, changed,
                           named_twice, dropped, at_stop)
    SELECT m.consultation_id, m.at, m.at,
           CASE WHEN EXISTS (SELECT 1 FROM warning w WHERE w.consultation_id = m.consultation_id AND w.kind = 'label_check_refused') THEN 'refused'
                WHEN m.outcome = 'ok' AND NOT EXISTS (SELECT 1 FROM warning w WHERE w.consultation_id = m.consultation_id AND w.kind = 'label_check_failed') THEN 'answered'
                ELSE 'failed' END,
           (SELECT w.detail FROM warning w WHERE w.consultation_id = m.consultation_id
                AND w.kind IN ('label_check_refused', 'label_check_failed') ORDER BY w.id LIMIT 1),
           1,
           (SELECT COUNT(*) FROM transcript_line t WHERE t.consultation_id = m.consultation_id AND t.n IS NOT NULL),
           '[' || m.id || ']',
           (SELECT COUNT(*) FROM transcript_line t WHERE t.consultation_id = m.consultation_id AND t.changed_by_check = 1),
           NULL, NULL, 1
    FROM model_call m
    WHERE m.job = 'label_check' AND m.consultation_id IS NOT NULL
      AND m.id = (SELECT MAX(x.id) FROM model_call x WHERE x.job = 'label_check' AND x.consultation_id = m.consultation_id);
UPDATE speaker_check SET named_twice = 0, dropped = 0 WHERE outcome = 'answered';

INSERT INTO speaker_check_change (check_id, line_n, label_before, label_after)
    SELECT s.id, t.n,
           CASE WHEN c.doctor_speaker IS NULL OR c.doctor_speaker = 'none' OR t.raw_speaker IS NULL THEN 'unsure'
                WHEN t.raw_speaker = c.doctor_speaker THEN 'doctor' ELSE 'patient' END,
           t.label
    FROM transcript_line t
    JOIN consultation c ON c.id = t.consultation_id
    JOIN speaker_check s ON s.consultation_id = t.consultation_id
    WHERE t.changed_by_check = 1 AND t.n IS NOT NULL
    ORDER BY t.consultation_id, t.n;
""",
    # Step 6d (spec 15.10, rulings 26 and 28 and the details of the step: The
    # record; the plan review, point 2): a mark gains the words as they now
    # stand on the line, which begin as the words heard; the time it was
    # settled, empty when it is not; and the first and the last line it was
    # heard on, which are never found again from typed words, so that its
    # row can always play the whole name. The words heard never change. A
    # version 9 folder comes forward with every row: each mark stands as it
    # was heard, none is settled, and its lines are those its places hold.
    10: """
ALTER TABLE drug_mark ADD COLUMN standing TEXT NOT NULL DEFAULT '';
UPDATE drug_mark SET standing = heard;
ALTER TABLE drug_mark ADD COLUMN settled_at TEXT;
ALTER TABLE drug_mark ADD COLUMN heard_first INTEGER NOT NULL DEFAULT 0;
ALTER TABLE drug_mark ADD COLUMN heard_last INTEGER NOT NULL DEFAULT 0;
UPDATE drug_mark SET heard_first = first_line,
    heard_last = COALESCE((SELECT MAX(json_extract(j.value, '$.line')) FROM json_each(drug_mark.places) AS j), first_line);
""",
    # Run 9b (spec 15.13, the details of the run: The record; rulings 5, 29 and 33; 7.3): the path a consultation
    # started with, where its language model and its transcription ran and whether its recording is sent after
    # Stop, with the checksum of the cloud statement that stood ticked; the speech sessions of a consultation whose
    # connection was lost, each with the second of the recording at which it opened and was lost, and that
    # session's own answer to which speaker was you; the session of every line; the recording sent after Stop,
    # with the job's name at the service, the delete and its proof, and never a key; and the first-run steps left
    # with Not now. The two settings and the tick are rows of the setting table, which needs no change. A version
    # 10 folder comes forward with every row: an older consultation reads this computer for both, and every line
    # of it is of session 1.
    11: """
ALTER TABLE consultation ADD COLUMN language_model_path TEXT NOT NULL DEFAULT 'this_computer';
ALTER TABLE consultation ADD COLUMN transcription_path TEXT NOT NULL DEFAULT 'this_computer';
ALTER TABLE consultation ADD COLUMN better_accuracy INTEGER NOT NULL DEFAULT 0;
ALTER TABLE consultation ADD COLUMN statement_sha256 TEXT;
ALTER TABLE live_line ADD COLUMN session INTEGER NOT NULL DEFAULT 1;
ALTER TABLE transcript_line ADD COLUMN session INTEGER NOT NULL DEFAULT 1;

CREATE TABLE speech_session (
    id INTEGER PRIMARY KEY,
    consultation_id INTEGER NOT NULL REFERENCES consultation(id),
    n INTEGER NOT NULL,
    opened_at_s REAL NOT NULL,
    lost_at_s REAL,
    reason TEXT,
    doctor_speaker TEXT,
    UNIQUE (consultation_id, n)
);

CREATE TABLE recording_upload (
    id INTEGER PRIMARY KEY,
    consultation_id INTEGER NOT NULL UNIQUE REFERENCES consultation(id),
    way TEXT NOT NULL CHECK (way IN ('tick', 'press')),
    sent_at TEXT NOT NULL,
    file_name TEXT NOT NULL,
    bytes INTEGER NOT NULL,
    job_id TEXT,
    result_at TEXT,
    seconds_to_result REAL,
    counted_s REAL,
    applied TEXT,
    delete_answer TEXT,
    asked_again TEXT,
    gone INTEGER,
    proof TEXT,
    failure TEXT
);

CREATE TABLE first_run_left (
    step TEXT PRIMARY KEY,
    left_at TEXT NOT NULL
);
""",
    # Run 9c (spec 15.13, ruling 52 and the details of the run: The record). What the record can show of the request
    # that carried a recording after Stop: never made; made with no connection to the service ever opened, so that
    # nothing left this computer; or made, where the app cannot show that nothing left. An upload of version 11 kept
    # only the bytes it was about to send: with any, its request counts as made.
    # And the two thresholds of the gate a consultation started with (7.3): none in a row from before they could be
    # set, which reads the defaults. Their bounds are the code's, not the table's.
    # And the moment the delete of a recording was judged, proven or not (the owner's ruling of 18 Nov 2026): the delete
    # and its proof run beside Stop, so a recording the service took may have no judgement yet, and the app finds
    # those at its start. Until version 11 an upload was judged before it ended; one that never ended is found.
    12: """
ALTER TABLE recording_upload ADD COLUMN request TEXT CHECK (request IN ('not_made', 'never_connected', 'made'));
UPDATE recording_upload SET request = CASE WHEN bytes > 0 THEN 'made' ELSE 'not_made' END;
ALTER TABLE consultation ADD COLUMN fewest_words INTEGER;
ALTER TABLE consultation ADD COLUMN low_score REAL;
ALTER TABLE recording_upload ADD COLUMN judged_at TEXT;
UPDATE recording_upload SET judged_at = COALESCE(result_at, sent_at)
    WHERE job_id IS NOT NULL AND (result_at IS NOT NULL OR failure IS NOT NULL);
""",
    # Run 9c, mail 5 (the owner's ruling of 20 Nov 2026). A recording still at the service when its consultation is
    # deleted: the job's name and the state of its delete, kept apart from the consultation, and nothing else: no
    # patient, no consultation's number, no word, no time. The row is dropped when the delete is proven or judged.
    # A version of its own: a folder that met version 12 before this table comes forward here. Made only if it is not
    # there: a folder opened on 20 Nov 2026, while the table stood in version 12's script, holds it already, in this shape.
    13: """
CREATE TABLE IF NOT EXISTS recording_left (
    job_id TEXT PRIMARY KEY,
    delete_status INTEGER,
    asks TEXT NOT NULL DEFAULT '[]'
);
""",
    # Run 10b: teaching mode's own tables (12.7; R24; 15.14, ruling 22 and the details of run 10b). Nothing here points
    # to a table of the clinic, and no table of the clinic points here. The one tie outside is teaching_call, which
    # names a row of the shared record of model calls, so that a case's calls go when the case goes. A case holds its
    # scenario as it stood at the start, so a kept case opens as it was whatever becomes of the bank's file. press is
    # the token of the press that started the case: the same press twice starts one case (R15). The turns are numbered
    # as the bench numbered them: the opening words are no turn, the learner's first line is turn 1. A flag holds its
    # own copy of the scenario and outlives its case (12.3, rule 7).
    14: """
CREATE TABLE teaching_case (
    id INTEGER PRIMARY KEY,
    press TEXT NOT NULL UNIQUE,
    started_at TEXT NOT NULL,
    source TEXT NOT NULL CHECK (source IN ('bank', 'fresh')),
    bank_number INTEGER,
    topic TEXT NOT NULL,
    level TEXT NOT NULL CHECK (level IN ('straightforward', 'hidden', 'noisy')),
    label TEXT NOT NULL CHECK (label IN ('ai', 'script', 'approved')),
    language_model TEXT NOT NULL CHECK (language_model IN ('this_computer', 'claude')),
    step TEXT NOT NULL CHECK (step IN ('writing', 'history', 'examination', 'question_1', 'question_2', 'question_3',
                                       'feedback', 'done')),
    scenario TEXT,
    failure TEXT,
    history_ended_at TEXT,
    examination_finished_at TEXT,
    answer_differential TEXT,
    answer_investigations TEXT,
    answer_plan TEXT,
    feedback TEXT,
    finished_at TEXT
);
CREATE TABLE teaching_turn (
    id INTEGER PRIMARY KEY,
    case_id INTEGER NOT NULL REFERENCES teaching_case(id),
    n INTEGER NOT NULL,
    speaker TEXT NOT NULL CHECK (speaker IN ('doctor', 'patient')),
    text TEXT NOT NULL,
    facts_used TEXT,
    at TEXT NOT NULL,
    UNIQUE (case_id, n)
);
CREATE TABLE teaching_examined (
    id INTEGER PRIMARY KEY,
    case_id INTEGER NOT NULL REFERENCES teaching_case(id),
    n INTEGER NOT NULL,
    text TEXT NOT NULL,
    asked TEXT NOT NULL,
    not_in_case TEXT NOT NULL,
    at TEXT NOT NULL,
    UNIQUE (case_id, n)
);
CREATE TABLE teaching_call (
    call_id INTEGER PRIMARY KEY REFERENCES model_call(id),
    case_id INTEGER NOT NULL REFERENCES teaching_case(id)
);
CREATE TABLE teaching_flag (
    id INTEGER PRIMARY KEY,
    case_id INTEGER UNIQUE,
    flagged_at TEXT NOT NULL,
    source TEXT NOT NULL,
    bank_number INTEGER,
    topic TEXT NOT NULL,
    level TEXT NOT NULL,
    label TEXT NOT NULL,
    note TEXT NOT NULL,
    scenario TEXT NOT NULL
);
""",
    15: """
CREATE TABLE alba_said (
    id INTEGER PRIMARY KEY,
    consultation_id INTEGER NOT NULL REFERENCES consultation(id),
    n INTEGER NOT NULL,
    span INTEGER NOT NULL,
    kind TEXT NOT NULL CHECK (kind IN ('telling', 'question')),
    words TEXT NOT NULL,
    pass_n INTEGER,
    place INTEGER,
    offset_s REAL NOT NULL,
    sound_s REAL NOT NULL,
    began_s REAL NOT NULL,
    played_s REAL,
    ended_s REAL,
    how TEXT CHECK (how IN ('ended', 'stopped', 'failed', 'page_gone', 'by_itself', 'consultation_stopped')),
    cut_s REAL,
    told INTEGER,
    failure TEXT,
    silence_to_s REAL,
    tail_s REAL NOT NULL,
    voice TEXT NOT NULL,
    made_at TEXT NOT NULL,
    UNIQUE (consultation_id, n)
);
CREATE TABLE alba_check (
    id INTEGER PRIMARY KEY,
    at TEXT NOT NULL,
    speaker TEXT NOT NULL,
    microphone TEXT NOT NULL,
    heard INTEGER,
    level_db REAL,
    room_db REAL,
    delay_s REAL,
    tail_s REAL,
    answer TEXT CHECK (answer IN ('yes', 'no')),
    passed INTEGER NOT NULL,
    failure TEXT CHECK (failure IN ('no', 'not_heard', 'tail_over', 'play_failed', 'mic_refused')),
    voice TEXT
);
ALTER TABLE consultation ADD COLUMN alba_voice INTEGER;
ALTER TABLE consultation ADD COLUMN alba_check_id INTEGER;
""",
    # 11b: the mark of a consultation whose patient was the stand-in, a test voice (15.15, ruling 36). Every older row 0.
    16: """
ALTER TABLE consultation ADD COLUMN standin INTEGER NOT NULL DEFAULT 0;
""",
}
