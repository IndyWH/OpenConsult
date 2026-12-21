"""The two checks of a question before Alba speaks it (ruling 39, 19 Dec 2026;
mail 25 of run 12b): has the patient answered it already? Made sentences
only; what the model says is the bench's to count."""

import hashlib

import pytest

from openconsult.alba import history as alba_history, pairs, questions, words
from openconsult.alba.history import OPEN, PRESENTING
from openconsult.bench import interview_counts, interview_files
from openconsult.llm.jobs import job
from openconsult.prompts import loader
from tests.fakes import ALARM_FIRES, ALARM_QUIET, ASSESSMENT, reply
from tests.test_alba_flags import F1, flags, kinds
from tests.test_alba_history import PATIENT, made
from tests.test_alba_interviews import (ENDS, FIXED_TWO, PLAN, Q1, Q2, Q3, areas, asked, bench, labels,  # noqa: F401
                                        one_question)

HELD = "Have you had any thoughts of harming yourself?"
REFUSED = "Do you have a rash, itch, or lump?"


def says(answered, why="made up"):
    return {"reasoning": why, "answered": answered}


LISTED = says(False, "Made-up: a listed question, not answered.")      # a check of her list (ruling 41)


def counted(whole, writer):
    return interview_counts.interview_counts(whole, [writer.read(PLAN.id, name) for name in labels(writer)])


def outcomes(whole):
    return [(a["question"], a["outcome"], a["reason"]) for a in whole["attempts"] if a["outcome"] != "nothing_more"]


def test_ruling_39_the_three_files_are_the_tested_bytes_and_the_two_jobs_share_the_form_and_the_frame():
    for data, key, digest in (
            (loader.prompt_bytes("alba_check"), "alba_check", "19e89561cf6474415ae081eb04f7c9391f26508d602a0b1f0a575a23acd1a332"),
            (loader.prompt_bytes("alba_second_check"), "alba_second_check",
             "6c8c859e83dcb609e3d7ad7fcbd23cf173c23fba099f446bcdad84c5c4c4fbbe"),
            (loader.json_bytes("alba_check.form"), "alba_check.form", "78201a3c800f68fd3898fa0062aac7e62f20d4bd470e66c573bed8ead8f6989d"),
            ((loader.FOLDER / "alba_check.frame.txt").read_bytes(), "alba_check.frame",
             "21aa69134c1af952d88a46872f9022fce5006e3ba2e3bfb87c7689b52e181b20")):
        assert hashlib.sha256(data).hexdigest() == digest == loader.APPROVED_BYTES[key]
    for name in ("alba_check", "alba_second_check"):
        found = job(name)
        assert (found.prompt, found.form, found.frames, found.max_tokens, found.timeout_s) == (
            name, "alba_check", ("alba_check",), 200, 10.0)


def test_ruling_39_the_message_of_a_check_is_her_question_calls_up_to_the_barred_questions_and_then_the_question():
    found = made()
    found.begin()
    found.assessed(["Made-up condition A"], ["A made-up question?"])
    found.speak(Q1, OPEN, 0.0)
    found.answered("Badly, {question} stays", 36.0)               # braces in a reply are never read as a slot
    found.attempt(REFUSED, "refused", OPEN, found.judge(REFUSED))
    message = pairs.check_message(found, PATIENT, Q2)
    assert message == (
        "The patient is a 34-year-old woman.\n\nWHAT THE PATIENT SAID FIRST:\nI have been tired for three months.\n\n"
        f"ALBA'S QUESTIONS SO FAR, EACH WITH THE PATIENT'S ANSWER:\n1. Alba asked: {Q1}\n   The patient answered: "
        f"Badly, {{question}} stays\n\nTHE QUESTION ALBA MAY ASK NOW:\n{Q2}")
    before = pairs.question_message(found, PATIENT, OPEN, 36.0).split("QUESTIONS ALBA MAY NOT ASK:\n")[0]
    assert message == before + "THE QUESTION ALBA MAY ASK NOW:\n" + Q2          # as the replays sent it


def test_ruling_39_the_second_check_is_sent_only_after_the_first_says_answered_on_the_same_message(bench):  # noqa: F811
    whole, engine, writer = bench(one_question(alba_question=[asked(Q1), asked(Q2), ENDS],
                                               alba_check=[LISTED, says(False), LISTED, says(True), LISTED],
                                               alba_second_check=[says(False)]))
    assert [p["question"] for p in whole["pairs"]] == [Q1, Q2, *FIXED_TWO] and whole["stops"] == []    # one true stops nothing
    first, second = engine.calls_for("alba_check"), engine.calls_for("alba_second_check")
    assert len(first) == 5 and len(second) == 1 and second[0].user == first[3].user
    assert (first[0].max_tokens, first[0].system) == (200, loader.prompt("alba_check"))
    assert second[0].system == loader.prompt("alba_second_check")
    at = kinds(writer).index("second_check")
    assert kinds(writer)[at - 5:at + 2] == ["alarm", "list_check", "question", "assessment", "check", "second_check", "patient"]
    assert counted(whole, writer)["checks"] == {"first": 2, "second": 1, "stopped": 0, "failed": 0, "cut": 0, "list_first": 3,
                                                "list_second": 0, "cleared": 0, "list_failed": 0, "list_cut": 0}


def test_ruling_39_both_true_is_a_refusal_with_its_own_reason_a_failed_try_and_a_question_she_may_not_ask(bench):  # noqa: F811
    whole, engine, writer = bench(one_question(alba_question=[asked(Q1), asked(Q2), asked(Q3), ENDS],
                                               alba_check=[LISTED, says(False), LISTED, says(True), says(False), LISTED],
                                               alba_second_check=[says(True)]))
    assert [p["question"] for p in whole["pairs"]] == [Q1, Q3, *FIXED_TWO]
    assert outcomes(whole) == [(Q1, "spoken", None), (Q2, "refused", questions.ALREADY_ANSWERED), (Q3, "spoken", None)]
    assert [a["try_n"] for a in whole["attempts"][1:3]] == [1, 2] and whole["attempts"][1]["slot"] == whole["attempts"][2]["slot"]
    assert whole["barred"] == [Q2] and f"QUESTIONS ALBA MAY NOT ASK:\n- {Q2}\n" in engine.calls_for("alba_question")[2].user
    assert all(Q2 not in call.user for call in engine.calls_for("teaching_patient"))                    # never spoken
    assert whole["allowance"] == {PRESENTING: 6} and counted(whole, writer)["refused"] == {questions.ALREADY_ANSWERED: 1}


@pytest.mark.parametrize("first", [asked(REFUSED), asked(Q2)])
def test_rulings_23_and_39_a_stop_after_a_stop_or_a_refusal_closes_the_area_as_two_failed_tries_do(bench, first):  # noqa: F811
    stops = [says(True)] * (2 if first["question"] == Q2 else 1)
    whole, engine, _ = bench(one_question(alba_question=[asked(Q1), first, asked(Q3)], alba_check=[LISTED, says(False), LISTED, *stops],
                                          alba_second_check=stops))
    assert whole["covered"] == [{"area": PRESENTING, "opened": True, "closed": "two_failed"}]
    assert [p["question"] for p in whole["pairs"]] == [Q1, *FIXED_TWO] and len(whole["stops"]) == len(stops)
    assert len(engine.calls_for("alba_area")) == 1 and whole["for_the_doctor"]["ended"] == alba_history.FINISHED


@pytest.mark.parametrize("bad, cut", [("not the form", 0), (reply("{", ended="cut"), 1), ({"reasoning": "made up"}, 0)])
@pytest.mark.parametrize("which", ["alba_check", "alba_second_check"])
def test_ruling_39_R30_a_failed_a_cut_and_an_empty_check_stop_nothing_and_are_counted(bench, which, bad, cut):  # noqa: F811
    script = {"alba_check": [says(True)], "alba_second_check": [says(True)], which: [bad]}
    whole, engine, writer = bench(one_question(**{**script, "alba_check": [LISTED, *script["alba_check"], LISTED]}))
    assert [p["question"] for p in whole["pairs"]] == [Q1, *FIXED_TWO] and whole["stops"] == []
    sent = 1 if which == "alba_second_check" else 0               # a first check that failed sends no second
    assert len(engine.calls_for("alba_check")) == 3 and len(engine.calls_for("alba_second_check")) == sent
    assert counted(whole, writer)["checks"] == {"first": 1, "second": sent, "stopped": 0, "failed": 1, "cut": cut, "list_first": 2,
                                                "list_second": 0, "cleared": 0, "list_failed": 0, "list_cut": 0}


def test_ruling_39_no_check_of_a_fixed_a_held_a_refused_or_a_dropped_question(bench):  # noqa: F811
    whole, engine, _ = bench(one_question(alarm=[ALARM_QUIET, ALARM_FIRES, ALARM_QUIET],
                                          alba_question=[asked(Q1), asked(Q2), asked(HELD), asked(REFUSED), asked(Q3), ENDS]))
    assert [o for _, o, _ in outcomes(whole)] == ["spoken", "dropped", "held", "refused", "spoken"]
    assert [p["question"] for p in whole["pairs"]] == [Q1, Q3, *FIXED_TWO]
    listed = ASSESSMENT["questions_to_ask"][0]                              # her list's, read by the checks of ruling 41
    assert [call.user.rsplit("\n", 1)[1] for call in engine.calls_for("alba_check")] == [listed, Q1, listed, Q3, listed]


def test_ruling_39_a_red_flag_question_of_the_second_part_is_checked_too_and_a_stop_keeps_her_in_it(bench):  # noqa: F811
    whole, _, _ = bench(one_question(alba_question=[asked(Q1), ENDS, asked(F1), asked(Q2), ENDS], alba_flags=[flags(F1)],
                                     alba_check=[LISTED, says(False), LISTED, LISTED, says(True), says(False), LISTED],
                                     alba_second_check=[says(True)]))
    assert [(p["question"], p["second"]) for p in whole["pairs"][:2]] == [(Q1, False), (Q2, True)]
    assert [(stop["area"], stop["place"], stop["question"]) for stop in whole["stops"]] == [(PRESENTING, 2, F1)]


def test_ruling_39_the_record_and_the_doctors_file_hold_each_stop_in_order_with_both_reasonings_word_for_word(bench):  # noqa: F811
    whole, _, _ = bench(one_question(alba_question=[asked(Q1), asked(Q2), ENDS, asked(Q3)], alba_area=[areas("Skin"), areas()],
                                     alba_check=[LISTED, says(False), LISTED, says(True, "Made-up reason one."),
                                                 says(True, "Made-up reason three.")],
                                     alba_second_check=[says(True, "Made-up reason two."), says(True, "Made-up reason four.")]))
    assert whole["stops"] == [
        {"area": PRESENTING, "place": 2, "question": Q2, "first": "Made-up reason one.", "second": "Made-up reason two."},
        {"area": "Skin", "place": 2, "question": Q3, "first": "Made-up reason three.", "second": "Made-up reason four."}]
    text = interview_files.for_the_doctor(whole)
    part = text.split("Not asked, as the patient had answered it already by two checks:\n")[1].split("\n\n")[0]
    assert part == (f"  before question 2, {PRESENTING}: {Q2}\n    first check: Made-up reason one.\n    second check: Made-up reason two.\n"
                    f"  before question 2, Skin: {Q3}\n    first check: Made-up reason three.\n    second check: Made-up reason four.")
    assert text.split("\nRefused:\n")[1].startswith("  (none)") and text.count(Q2) == 1                  # in its own part alone
    heard = interview_files.as_heard(whole)
    assert Q2 not in heard and "Made-up reason" not in heard and words.INVITATION in heard
    none = interview_files.for_the_doctor({**whole, "stops": []})
    assert "by two checks:\n  (none)\n" in none


def test_ruling_39_the_wait_of_a_slot_counts_the_checks():
    calls = [{"kind": "question", "together": "alarm", "after_answer": 1, "both_ms": 900, "wall_ms": 700},
             {"kind": "assessment", "together": None, "after_answer": 1, "both_ms": None, "wall_ms": 3000},
             {"kind": "check", "together": None, "after_answer": 1, "both_ms": None, "wall_ms": 240},
             {"kind": "second_check", "together": None, "after_answer": 1, "both_ms": None, "wall_ms": 250},
             {"kind": "question", "together": None, "after_answer": 1, "both_ms": None, "wall_ms": 500},
             {"kind": "check", "together": None, "after_answer": 1, "both_ms": None, "wall_ms": 240}]
    assert interview_counts.slot_waits({"x": calls}) == [900 + 240 + 250 + 500 + 240]
