"""The record of Alba's words (spec 15.15, ruling 4; 9.4; 6.5; 15.11
ruling 8; D44; the details of run 11a): version 15 only creates and adds;
each thing she says is a row of its own, numbered in the consultation,
with its words, where they came from, its times, how its span ended,
where she was cut, and whether the patient was told; a delete takes the
rows in its one transaction and its audit line holds no word of hers.
Made-up rows only."""

from __future__ import annotations

import json

import pytest

from openconsult import schema
from openconsult.alba.said import (BY_ITSELF, CONSULTATION_STOPPED, ENDED, FAILED, PAGE_GONE, QUESTION, STOPPED, TELLING,
                                   Part, Said)
from openconsult.consult import deletion
from openconsult.consult.consultations import Consultations
from openconsult.db import open_database

VOICE = {"piper": "1.8.0", "sha256": "made", "revision": "made"}
NEW_TABLES = {"alba_said", "alba_check"}


def made_db(tmp_path, clock):
    db = open_database(tmp_path / "openconsult.db")
    db.execute("INSERT INTO patient (name, date_of_birth, sex, created_at) VALUES ('Made-up', '1990-01-01', 'F', 't')")
    rows = Consultations(db, clock)
    return db, rows, rows.start(1, 15, "nemotron", "vllm", None, "tag", None, 2)


def test_6_5_a_folder_of_version_14_comes_forward_to_15_which_only_creates_and_adds_columns(tmp_path, monkeypatch, clock):
    monkeypatch.setattr(schema, "VERSION", 14)
    old, rows, cid = made_db(tmp_path, clock)
    old.execute("INSERT INTO setting (name, value, changed_at) VALUES ('made_setting', 'made', 't')")
    assert old.version() == 14 and not NEW_TABLES & set(old.tables())
    older = set(old.tables())
    before = {t: [tuple(r) for r in old.query(f"SELECT * FROM {t}")] for t in older - {"schema_version"}}
    old.close()
    monkeypatch.setattr(schema, "VERSION", 15)
    new = open_database(tmp_path / "openconsult.db")
    assert new.version() == 15 and set(new.tables()) == older | NEW_TABLES
    after = {t: [tuple(r) for r in new.query(f"SELECT * FROM {t}")] for t in older - {"schema_version"}}
    assert {t: v for t, v in after.items() if t != "consultation"} == {t: v for t, v in before.items() if t != "consultation"}
    # The consultation gains two columns, empty for a consultation of before: no voice was held, no check was in force.
    assert [row[:-2] for row in after["consultation"]] == before["consultation"]
    assert [row[-2:] for row in after["consultation"]] == [(None, None)]
    assert Consultations(new, clock).get(cid)["alba_voice"] is None
    new.close()


def test_ruling_4_each_thing_she_says_is_a_row_with_its_words_its_source_its_times_and_her_stamp(tmp_path, clock):
    db, rows, cid = made_db(tmp_path, clock)
    said = Said(db, clock)
    telling = Part(TELLING, "Hello. I am Alba, a computer voice.", None, None, 0.0, 6.39)
    question = Part(QUESTION, "Where is the pain?", 3, 1, 6.79, 1.5)
    assert said.add_span(cid, 1, [telling, question], began_s=12.5, tail_s=0.4, voice=VOICE) == [1, 2]
    assert said.add_span(cid, 2, [Part(QUESTION, "When did it start?", 4, 0, 0.0, 1.2)], 40.0, 0.4, VOICE) == [3]
    said.played(cid, 1, 12.75)
    said.end_span(cid, 1, ENDED, 21.3, None)
    said.silence_ended(cid, 1, 21.7)
    got = said.of(cid)
    assert [(r["n"], r["span"], r["kind"], r["words"], r["pass_n"], r["place"]) for r in got] == [
        (1, 1, TELLING, telling.words, None, None), (2, 1, QUESTION, "Where is the pain?", 3, 1), (3, 2, QUESTION, "When did it start?", 4, 0)]
    first = got[0]
    assert (first["began_s"], first["played_s"], first["ended_s"], first["how"], first["cut_s"], first["told"], first["silence_to_s"],
            first["tail_s"]) == (12.5, 12.75, 21.3, ENDED, None, 1, 21.7, 0.4)
    assert got[1]["told"] is None and got[1]["cut_s"] is None and json.loads(first["voice"]) == VOICE and first["made_at"]
    assert got[2]["how"] is None                       # the span still open: no end is written before it ends
    with pytest.raises(ValueError):
        said.end_span(cid, 2, "made-up", 41.0, None)
    db.close()


@pytest.mark.parametrize("how, at_s, telling_cut, told, question_cut", [
    (STOPPED, 3.0, 3.0, 0, None),          # cut in the telling: not told, the question not reached
    (STOPPED, 7.29, None, 1, 0.5),         # past the telling's end: told; cut half a second into the question
    (FAILED, 0.0, None, 0, None),          # failed before a sound: not told
    (PAGE_GONE, None, None, 0, None),      # where she was is not known: not told, so the next tap tells again
    (BY_ITSELF, None, None, 0, None),
    (CONSULTATION_STOPPED, 2.0, 2.0, 0, None),
])
def test_ruling_9_and_R16_where_she_was_cut_and_whether_the_patient_was_told(tmp_path, clock, how, at_s, telling_cut, told, question_cut):
    db, rows, cid = made_db(tmp_path, clock)
    said = Said(db, clock)
    said.add_span(cid, 1, [Part(TELLING, "t", None, None, 0.0, 6.39), Part(QUESTION, "q?", 1, 0, 6.79, 1.5)], 1.0, 0.3, VOICE)
    said.end_span(cid, 1, how, 9.0, at_s, failure="made-up reason" if how == FAILED else None)
    first, second = said.of(cid)
    assert (first["cut_s"], first["told"], second["cut_s"], second["how"]) == (telling_cut, told, question_cut, how)
    assert first["failure"] == ("made-up reason" if how == FAILED else None)
    db.close()


def test_D44_a_delete_takes_her_rows_in_its_one_transaction_and_its_line_counts_them_with_no_word(tmp_path, clock):
    db, rows, cid = made_db(tmp_path, clock)
    quiet = rows.start(1, 15, "nemotron", "vllm", None, "tag", None, 2)
    said = Said(db, clock)
    said.add_span(cid, 1, [Part(TELLING, "Hello words", None, None, 0.0, 6.0), Part(QUESTION, "Pain words?", 1, 0, 6.4, 1.0)], 1.0, 0.3, VOICE)
    with db.transaction() as con:
        counts, none = deletion.delete_rows(con, cid), deletion.delete_rows(con, quiet)
    assert said.of(cid) == [] and rows.get(cid) is None and counts["things_alba_said"] == 2
    line = deletion.Deleted(cid, 1, "2026-12-01", counts, None, 0).line()
    assert ", 2 things alba said, " in line and "words" not in line.lower()
    # Where she never spoke the line reads as it always did.
    assert "alba" not in deletion.Deleted(quiet, 1, "2026-12-01", none, None, 0).line()
    db.close()


def test_R6_her_rows_are_never_lines_of_the_transcript(tmp_path, clock):
    db, rows, cid = made_db(tmp_path, clock)
    Said(db, clock).add_span(cid, 1, [Part(QUESTION, "Where is the pain?", 1, 0, 0.0, 1.0)], 1.0, 0.3, VOICE)
    assert rows.transcript_lines(cid) == [] and rows.live_lines(cid) == []
    assert db.query_one("SELECT COUNT(*) AS n FROM transcript_line")["n"] == 0
    db.close()
