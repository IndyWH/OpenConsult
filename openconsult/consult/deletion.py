"""One delete that really deletes (spec 15.11 ruling 8; D44; V1_LESSONS
10.3, 10.4, 10.5): the rows of one consultation in one transaction, the
recording file after, and one audit line with the patient's number, the
consultation's date and the counts, never a word of the note or the
transcript. No undo, no void state, no purge step. A consultation that
is not final is refused (Stop first), and so is one that is gone, so a
second delete is refused and never repeated. A crash between the rows
and the file leaves a file with no row, which the start-up sweep of
orphans reports. A patient is deleted only when no consultation is left.

Delete is never refused because a recording of the consultation is still
at the cloud service (the owner's ruling of 20 Nov 2026): the delete
there is finished apart from the consultation (consult/whole.py)."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from openconsult.consult.recording import folder_of
from openconsult.consult.session_rows import keep_left


class NotFinal(Exception):
    """Stop first: a live or stopping consultation is never deleted."""


class NoSuchConsultation(Exception):
    pass


class ConsultationsRemain(Exception):
    """A patient is deleted only when no consultation is left."""


# The rows of a consultation, children first, each with its count's name.
ROW_DELETIONS = (
    # The letters of 8a go first: they rest on the approval and the model calls.
    ("letter_edits", "DELETE FROM letter_edit WHERE letter_id IN (SELECT id FROM letter WHERE consultation_id = ?)"),
    ("letter_approvals", "DELETE FROM letter_approval WHERE letter_id IN (SELECT id FROM letter WHERE consultation_id = ?)"),
    ("letters", "DELETE FROM letter WHERE consultation_id = ?"),
    ("referral_items", "DELETE FROM referral_item WHERE consultation_id = ?"),
    ("referral_lists", "DELETE FROM referral_list WHERE consultation_id = ?"),
    ("edits", "DELETE FROM note_edit WHERE entry_id IN (SELECT e.id FROM note_entry e JOIN note_draft d ON d.id = e.draft_id "
              "WHERE d.consultation_id = ?)"),
    ("entries", "DELETE FROM note_entry WHERE draft_id IN (SELECT id FROM note_draft WHERE consultation_id = ?)"),
    ("approvals", "DELETE FROM note_approval WHERE consultation_id = ?"),
    ("refusals", "DELETE FROM note_refusal WHERE consultation_id = ?"),
    ("drafts", "DELETE FROM note_draft WHERE consultation_id = ?"),
    ("transcript_edits", "DELETE FROM transcript_edit WHERE consultation_id = ?"),
    # The rows of 6c: the marks before their call, the changes before their run, both before the model calls.
    ("drug_marks", "DELETE FROM drug_mark WHERE consultation_id = ?"),
    ("drug_name_calls", "DELETE FROM drug_name_call WHERE consultation_id = ?"),
    ("check_changes", "DELETE FROM speaker_check_change WHERE check_id IN (SELECT id FROM speaker_check WHERE consultation_id = ?)"),
    ("check_runs", "DELETE FROM speaker_check WHERE consultation_id = ?"),
    ("speech_sessions", "DELETE FROM speech_session WHERE consultation_id = ?"),
    ("recordings_sent", "DELETE FROM recording_upload WHERE consultation_id = ?"),
    ("lines", "DELETE FROM transcript_line WHERE consultation_id = ?"),
    ("live_lines", "DELETE FROM live_line WHERE consultation_id = ?"),
    ("warnings", "DELETE FROM warning WHERE consultation_id = ?"),
    ("passes", "DELETE FROM cds_pass WHERE consultation_id = ?"),
    ("guideline_answers", "DELETE FROM guideline_answer WHERE consultation_id = ?"),
    ("model_calls", "DELETE FROM model_call WHERE consultation_id = ?"),
    # What Alba said in it (run 11a): text of hers alone, never a line of the transcript.
    ("things_alba_said", "DELETE FROM alba_said WHERE consultation_id = ?"),
    ("consultation", "DELETE FROM consultation WHERE id = ?"),
)


WHEN_ANY = ("speech_sessions", "recordings_sent", "things_alba_said")


@dataclass(frozen=True)
class Deleted:
    consultation_id: int
    patient_id: int
    date: str
    counts: dict
    file_name: str | None
    file_bytes: int

    def line(self) -> str:
        """The audit line: numbers only, never words."""
        # The rows of runs 9b and 11a are named only where a consultation has any: a consultation whose connection was
        # never lost, whose recording was never sent and where Alba never spoke has none, and its line reads as it always did.
        parts = ", ".join(f"{self.counts[name]} {name.replace('_', ' ')}" for name, _ in ROW_DELETIONS
                          if name != "consultation" and (name not in WHEN_ANY or self.counts[name]))
        file_part = f"1 recording file, {self.file_bytes} bytes" if self.file_name else "no recording file"
        return f"patient {self.patient_id}, consultation {self.consultation_id} of {self.date}: {parts}, {file_part}"


def delete_rows(con, consultation_id: int) -> dict:
    """Every row of the consultation, children first, on one connection
    inside the caller's transaction; the counts by name."""
    counts = {}
    for name, sql in ROW_DELETIONS:
        counts[name] = con.execute(sql, (consultation_id,)).rowcount
    return counts


def delete_consultation(p, consultation_id: int) -> Deleted:
    """The one function. Rows first, in one transaction; then the file;
    then the audit line; the object closed and dropped from the running
    table, so no thread of a deleted consultation lives on in the room."""
    row = p.consultations.get(consultation_id)
    if row is None:
        raise NoSuchConsultation(consultation_id)
    if row["state"] != "final":
        raise NotFinal(consultation_id)
    with p.db.transaction() as con:
        # A recording of it still at the service, its delete there neither proven nor judged: the job's name and the
        # state of that delete are kept apart, in this same transaction, and nothing else of the consultation.
        left = keep_left(con, consultation_id)
        counts = delete_rows(con, consultation_id)
    file_name, file_bytes = row["recording_file"], 0
    if file_name:
        path = folder_of(p.settings.data_folder) / file_name
        if path.is_file():
            file_bytes = path.stat().st_size
            path.unlink()
        else:
            file_name = None
    dropped = p.running.pop(consultation_id, None)
    if dropped is not None:
        dropped.close()
    date = datetime.fromisoformat(row["started_at"]).date().isoformat()
    deleted = Deleted(consultation_id, row["patient_id"], date, counts, file_name, file_bytes)
    p.audit.record("consultation.deleted", deleted.line())
    if left:
        # The thread that is asking goes on and drops the kept name itself; where none is asking, one is started now.
        p.whole.prove_left(p.consultations, p.audit, left, consultation_id)
    return deleted


def delete_patient(p, patient_id: int) -> None:
    """Allowed only when no consultation is left (ruling 8); the changes
    and the row go in one transaction; the audit line keeps the number."""
    if p.patients.get(patient_id) is None:
        raise NoSuchConsultation(patient_id)
    if p.consultations.of_patient(patient_id):
        raise ConsultationsRemain(patient_id)
    with p.db.transaction() as con:
        con.execute("DELETE FROM patient_change WHERE patient_id = ?", (patient_id,))
        con.execute("DELETE FROM patient WHERE id = ?", (patient_id,))
    p.audit.record("patient.deleted", f"patient {patient_id}")
