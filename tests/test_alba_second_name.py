"""The area name of the second part of the presenting problem (15.16, ruling
51, 22 Dec 2026; mail 32 of run 12b): her question call alone is told it,
and code goes by the presenting problem as before. Made sentences only."""

import json

import pytest

from openconsult.alba import history as alba_history, pairs, words
from openconsult.alba.history import CLOSED, PRESENTING
from openconsult.bench import interview_files
from tests.test_alba_flags import F1, F2, flags
from tests.test_alba_history import PATIENT, made
from tests.test_alba_interviews import ENDS, Q1, Q2, areas, asked, bench, one_question  # noqa: F401
from tests.test_alba_second_part import FOUR, HELD, SIX, patient, second

NAME = "Red flags and safety questions"
LINE = "THE AREA ALBA IS IN NOW:\n"


def told(call):
    return call.user.split(LINE)[1].split("\n")[0]


def test_ruling_51_the_second_part_is_told_the_new_name_and_the_first_part_and_an_area_after_it_their_own(bench):  # noqa: F811
    _, engine, _ = bench(one_question(teaching_patient=patient(3), alba_flags=[flags(F1, F2)], alba_area=[areas("Skin"), areas()],
                                      alba_question=[asked(Q1), ENDS, asked(F1), ENDS, asked(Q2), ENDS]))
    sent = engine.calls_for("alba_question")
    assert words.RED_FLAGS_AREA == NAME
    assert [told(call) for call in sent] == [PRESENTING, PRESENTING, NAME, NAME, "Skin", "Skin"]
    assert [call.user.count(NAME) for call in sent] == [0, 0, 1, 1, 0, 0]                 # in that one line and nowhere else


def test_ruling_51_the_record_the_bound_and_the_doctors_file_go_by_the_presenting_problem(bench):  # noqa: F811
    whole, engine, _ = bench(one_question(teaching_patient=patient(10), alba_question=[asked(q) for q in SIX + FOUR],
                                          alba_flags=[flags(*FOUR)]))
    assert second(whole) == FOUR and {p["area"] for p in whole["pairs"][:10]} == {PRESENTING}
    assert {a["area"] for a in whole["attempts"]} == {PRESENTING}
    assert whole["covered"] == [{"area": PRESENTING, "opened": True, "closed": "bound"}] and whole["allowance"] == {PRESENTING: 6}
    assert whole["second_part"]["allowance"] == alba_history.BOUND_SECOND == 4
    assert NAME not in json.dumps(whole) and NAME not in interview_files.for_the_doctor(whole) + interview_files.as_heard(whole)
    assert engine.calls_for("alba_check") and all(NAME not in call.user for call in engine.calls if call.job != "alba_question")


@pytest.mark.parametrize("question", ["Have you ever had made-up condition A?", HELD, Q1, F1])
def test_ruling_51_the_checks_of_code_judge_a_question_of_the_second_part_as_in_the_first(question):
    found = made()
    found.begin()
    found.speak(Q1, CLOSED, 0.0)
    found.answered("Made up.", 36.0)
    found.assessed(["Made-up condition A"])
    before = found.judge(question)
    assert found.first_part_ended(alba_history.NOTHING_MORE, [F1]) and told_by(found) == NAME
    assert found.current == PRESENTING and found.judge(question) == before
    assert before.ok == (question == F1) and before.held == (question == HELD)


def told_by(found):
    return pairs.question_message(found, PATIENT, CLOSED, 36.0).split(LINE)[1].split("\n")[0]


def test_ruling_51_no_signpost_in_the_second_part_says_it(bench):  # noqa: F811
    whole, _, _ = bench(one_question(teaching_patient=patient(3), alba_flags=[flags(F1, F2)],
                                     alba_question=[asked(Q1), ENDS, asked(F1), asked(F2), ENDS]))
    assert [(p["second"], p["signpost"]) for p in whole["pairs"][:3]] == [(False, words.signpost(PRESENTING)), (True, None), (True, None)]
    with pytest.raises(KeyError):
        words.signpost(NAME)


def test_ruling_51_the_area_call_is_never_shown_the_name_and_cannot_choose_it(bench):  # noqa: F811
    _, engine, _ = bench(one_question(teaching_patient=patient(2), alba_flags=[flags(F1)], alba_question=[asked(Q1), ENDS, asked(F1), ENDS]))
    sent = engine.calls_for("alba_area") + engine.calls_for("alba_flags")
    assert len(sent) == 2 and all(NAME not in call.system + call.user + json.dumps(call.form) for call in sent)
    assert NAME not in words.AREAS
    found = made()
    found.begin()
    found.close_area(alba_history.NOTHING_MORE)
    assert found.choose([NAME]) == [] and found.current is None and found.chosen == [[]]
