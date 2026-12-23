"""The red-flag call (a trial by the owner's word of 19 Dec 2026, mail 20 of
run 12b; kept by ruling 36): made once, on the area call's words, when the
first part of the presenting problem ends; its list is shown to her
question call alone. Made sentences only."""

import hashlib

import pytest

from openconsult.alba import history as alba_history, pairs
from openconsult.alba.history import OPEN
from openconsult.bench import interview_counts
from openconsult.llm.jobs import job
from openconsult.prompts import loader
from tests.fakes import reply
from tests.test_alba_history import PATIENT, made
from tests.test_alba_interviews import (ENDS, PLAN, PRESENTING, Q1, Q2, Q3, Q4, areas, asked, bench, labels,  # noqa: F401
                                        one_question, said)

HEAD = "QUESTIONS BEING CONSIDERED:\n"
F1, F2 = "Has the made-up ache woken you?", "Have you lost any made-up weight?"


def flags(*questions):
    return {"reasoning": "made up", "questions": list(questions)}


def kinds(writer):
    return [name.split("-")[1] for name in labels(writer)]


def test_mail_20_the_two_files_are_the_approved_bytes_and_the_job_has_the_area_jobs_limits():
    for data, key, digest in (
            (loader.prompt_bytes("alba_flags"), "alba_flags", "085104d6b8621b8c7a9cd731a3deed61ad494d3968b6b21cb222acec57c5e1b6"),
            (loader.json_bytes("alba_flags.form"), "alba_flags.form", "efe81da6e825bf7e06630e3fa69794c18332d276a86078c7925e54156bc7fd75")):
        assert hashlib.sha256(data).hexdigest() == digest == loader.APPROVED_BYTES[key]
    area, red = job("alba_area"), job("alba_flags")
    assert (red.prompt, red.form) == ("alba_flags", "alba_flags")
    assert (red.frames, red.max_tokens, red.timeout_s) == (area.frames, area.max_tokens, area.timeout_s)


def test_mail_20_made_once_before_the_first_area_call_on_the_area_calls_message_and_never_again(bench):  # noqa: F811
    script = one_question(alba_question=[asked(Q1), ENDS, ENDS, asked(Q2), ENDS], alba_area=[areas("Skin"), areas()],
                          alba_flags=[flags(Q1)])              # one she has spoken: code takes none (ruling 73)
    whole, engine, writer = bench(script)
    sent = engine.calls_for("alba_flags")
    assert len(sent) == 1 and len(engine.calls_for("alba_area")) == 2
    assert sent[0].user == engine.calls_for("alba_area")[0].user.replace(f"- {PRESENTING}\n", "")
    first = kinds(writer).index("flags")
    assert kinds(writer)[first:first + 4] == ["flags", "list_check", "question", "area"] and kinds(writer).count("flags") == 1
    assert [writer.read(PLAN.id, labels(writer)[i])["together"] for i in (first, first + 3)] == [None, None]
    assert whole["flags"] == {"asked": True, "questions": [Q1]}


def test_mail_20_when_the_bound_ends_the_first_part_the_alarm_and_the_red_flag_call_go_together(bench):  # noqa: F811
    six = [Q1, Q2, Q3, Q4, "What were you doing when the made-up ache began?", "Who else at home has the made-up ache?"]
    _, _, writer = bench(one_question(teaching_patient=[said("A made-up story.")] + [said("A made-up answer.")] * 8,
                                      alba_question=[asked(q) for q in six], alba_flags=[flags(F1)]))
    at = kinds(writer).index("flags")
    two = [writer.read(PLAN.id, name) for name in labels(writer)[at - 1:at + 1]]
    assert [(c["kind"], c["together"]) for c in two] == [("alarm", "flags"), ("flags", "alarm")]
    assert len({c["both_ms"] for c in two}) == 1 and kinds(writer)[at + 1:at + 3] == ["list_check", "assessment"]


def test_mail_20_a_first_area_call_that_fails_is_asked_again_and_the_red_flag_call_is_not(bench):  # noqa: F811
    _, engine, _ = bench(one_question(alba_area=["not the form", areas()], alba_flags=[flags(F1)]))
    assert len(engine.calls_for("alba_area")) == 2 and len(engine.calls_for("alba_flags")) == 1


def test_mail_20_a_history_that_ends_before_its_first_area_call_has_no_red_flag_call(bench):  # noqa: F811
    whole, engine, _ = bench({"teaching_patient": [said("word " * 2400)]})           # 960 s of story: past the wall
    assert whole["for_the_doctor"]["ended"] == alba_history.WALL and engine.calls_for("alba_area") == []
    assert engine.calls_for("alba_flags") == [] and whole["flags"] == {"asked": False, "questions": None}


def test_mail_20_its_list_stands_after_the_assessments_questions_and_no_question_stands_twice():
    found = made()
    found.choose(["General health"])
    found.assessed(["Made-up condition A"], [Q1, Q2])
    found.flagged([F1, Q2, F2, F1])
    tail = "\n\nTHE AREA ALBA IS IN NOW:\n"
    assert HEAD + f"- {Q1}\n- {Q2}\n- {F1}\n- {F2}" + tail in pairs.question_message(found, PATIENT, OPEN, 0.0)
    found.assessed(["Made-up condition A"], [F2])                    # the newest assessment's, then what it does not hold
    assert HEAD + f"- {F2}\n- {F1}\n- {Q2}" + tail in pairs.question_message(found, PATIENT, OPEN, 0.0)
    found.assessed([], [])
    found.flagged([])
    assert HEAD + "(none)" + tail in pairs.question_message(found, PATIENT, OPEN, 0.0)


def test_mail_20_the_area_calls_message_holds_none_of_it_and_nothing_of_it_is_spoken_or_shown_to_the_doctor(bench):  # noqa: F811
    kept = "Have you had any thoughts of harming yourself?"                      # code never takes this one (ruling 73)
    whole, engine, _ = bench(one_question(alba_question=[asked(Q1), ENDS, asked(Q2), ENDS],
                                          alba_area=[areas("Skin"), areas()], alba_flags=[flags(kept)]))
    assert kept in engine.calls_for("alba_question")[2].user and kept not in engine.calls_for("alba_question")[1].user
    assert all(kept not in call.user for call in engine.calls                    # her list's checks read it (ruling 41)
               if call.job not in ("alba_question", "alba_check", "alba_second_check"))
    assert kept not in [p["question"] for p in whole["pairs"]] and kept not in str(whole["for_the_doctor"])


@pytest.mark.parametrize("answer, cut", [("not the form", False), (reply("{", ended="cut"), True)])
def test_mail_20_R30_a_failed_or_cut_call_leaves_no_list_stops_nothing_and_is_counted(bench, answer, cut):  # noqa: F811
    script = dict(alba_question=[asked(Q1), ENDS, asked(Q2), ENDS], alba_area=[areas("Skin"), areas()])
    whole, engine, writer = bench(one_question(**script, alba_flags=[answer]))
    assert whole["flags"] == {"asked": True, "questions": None} and len(engine.calls_for("alba_flags")) == 1
    assert whole["for_the_doctor"]["ended"] == alba_history.FINISHED and [p["question"] for p in whole["pairs"]][:2] == [Q1, Q2]
    calls = [writer.read(PLAN.id, name) for name in labels(writer)]
    counted = interview_counts.interview_counts(whole, calls)["flags"]
    assert [(c["ok"], c["cut"], c["listed"]) for c in counted] == [(False, cut, 0)]


def test_mail_20_the_wait_of_the_first_area_call_is_the_longest_of_what_goes_with_it():
    calls = {"x": [{"kind": "question", "together": "alarm", "after_answer": 5, "both_ms": 900, "wall_ms": 700},
                   {"kind": "area", "together": "flags", "after_answer": 5, "both_ms": 1100, "wall_ms": 400},
                   {"kind": "flags", "together": "area", "after_answer": 5, "both_ms": 1100, "wall_ms": 1090},
                   {"kind": "question", "together": None, "after_answer": 5, "wall_ms": 500}]}
    assert interview_counts.slot_waits(calls, {}) == [900 + 1100 + 500]
