"""Code takes the next question of her red-flag list when she is held or says
nothing more in the second part of the presenting problem (15.16, ruling 73,
23 Dec 2026; mail 47 of run 12b). Made sentences only."""

import pytest

from openconsult.alba import history as alba_history, questions
from openconsult.alba.history import CLOSED, PRESENTING
from openconsult.bench import interview_files
from tests.fakes import ALARM_FIRES, ALARM_QUIET
from tests.test_alba_checks import LISTED, REFUSED, says
from tests.test_alba_flags import F1, F2, flags, kinds
from tests.test_alba_history import made
from tests.test_alba_interviews import ENDS, FIXED_TWO, Q1, Q2, areas, asked, bench, one_question  # noqa: F401
from tests.test_alba_second_part import FOUR, HELD, patient, second


def run(bench, listed, *replies, n=6, **more):  # noqa: F811
    """One question, the first part ended by her, and then these replies in the second part."""
    return bench(one_question(teaching_patient=patient(n), alba_flags=[flags(*listed)],
                              alba_question=[asked(Q1), ENDS, *replies], **more))


def became(whole):
    """What became of each question from the second part on: its words, its end, and the reply code took it after."""
    return [(a["question"], a["outcome"], a["taken_after"]) for a in whole["attempts"][2:]]


def in_second(*listed):
    found = made()
    found.begin()
    found.speak(Q1, CLOSED, 0.0)
    found.answered("Made up.", 36.0)
    assert found.first_part_ended(alba_history.NOTHING_MORE, list(listed))
    return found


def test_ruling_73_after_a_held_reply_the_next_question_of_her_list_is_spoken_and_the_part_goes_on(bench):  # noqa: F811
    whole, engine, _ = run(bench, [F1, F2], asked(HELD), asked(F2), ENDS)
    assert became(whole) == [(HELD, "held", None), (F1, "spoken", "held"), (F2, "spoken", None), (None, "nothing_more", None)]
    assert second(whole) == [F1, F2] and len(engine.calls_for("alba_question")) == 5     # no second call in the slot of the hold
    assert whole["for_the_doctor"]["held"] == [HELD] and interview_files.for_the_doctor(whole).count(HELD) == 1


def test_ruling_73_after_nothing_more_code_goes_down_the_list_in_its_own_order_to_the_bound(bench):  # noqa: F811
    whole, _, writer = run(bench, [*FOUR, "Have you had any made-up chills?"], ENDS, ENDS, ENDS, ENDS)
    assert second(whole) == FOUR and [p["kind"] for p in whole["pairs"][1:5]] == [CLOSED] * 4
    assert became(whole) == [row for q in FOUR for row in ((None, "nothing_more", None), (q, "spoken", "nothing_more"))]
    assert whole["covered"] == [{"area": PRESENTING, "opened": True, "closed": "bound"}] and whole["second_part"]["allowance"] == 4
    assert [p["signpost"] for p in whole["pairs"][1:5]] == [None] * 4 and kinds(writer).count("area") == 1


def test_ruling_73_a_cleared_a_barred_a_spoken_and_a_self_harm_question_of_the_list_is_not_taken():
    found = in_second(F1, F2, Q1.upper(), HELD, Q2)
    assert found.next_flag() == F1
    found.list_checked(F1, "Made-up: the story says it.")
    assert found.next_flag() == F2
    found.attempt(F2, "refused", CLOSED, found.judge(F2))
    assert found.next_flag() == Q2                                            # not the one spoken, nor the one of self-harm
    found.speak(Q2, CLOSED, 36.0)
    assert found.next_flag() is None


@pytest.mark.parametrize("reply, after", [(ENDS, "nothing_more"), (asked(HELD), "held")])
def test_rulings_39_and_73_a_taken_question_the_two_checks_stop_or_code_refuses_is_followed_by_the_next(bench, reply, after):  # noqa: F811
    whole, engine, _ = run(bench, [REFUSED, F1, F2], reply, ENDS, alba_second_check=[says(True)],
                           alba_check=[LISTED, says(False), LISTED, LISTED, LISTED, LISTED, says(True), says(False)])
    assert became(whole)[1:4] == [(REFUSED, "refused", after), (F1, "refused", after), (F2, "spoken", after)]
    assert [a["reason"] for a in whole["attempts"][3:5]] == ["list", questions.ALREADY_ANSWERED]
    assert [stop["question"] for stop in whole["stops"]] == [F1] and whole["barred"][-2:] == [REFUSED, F1]
    assert second(whole) == [F2] and whole["covered"][0]["closed"] == "nothing_more"            # two of them: no failed try


def test_ruling_73_with_no_question_left_nothing_more_ends_the_part_as_before(bench):  # noqa: F811
    whole, _, writer = run(bench, [F1, HELD], asked(F1), ENDS)
    assert became(whole) == [(F1, "spoken", None), (None, "nothing_more", None)]
    assert whole["covered"] == [{"area": PRESENTING, "opened": True, "closed": "nothing_more"}] and kinds(writer).count("area") == 1


def test_ruling_73_a_hold_code_takes_a_question_after_counts_toward_no_ceiling_and_three_others_close_the_part(bench):  # noqa: F811
    holds = [asked(HELD + " " * n) for n in range(4)]
    whole, _, _ = run(bench, [F1], *holds, alba_second_check=[says(True)],
                      alba_check=[LISTED, says(False), LISTED, LISTED, says(True)])
    assert [(outcome, after) for _, outcome, after in became(whole)] == [("held", None), ("refused", "held")] + [("held", None)] * 3
    assert [a["try_n"] for a in whole["attempts"][2:]] == [1, 1, 2, 3, 4]                      # a taken one is no try of hers
    assert second(whole) == [] and whole["covered"][0]["closed"] == "three_holds"


def test_r29_and_ruling_73_an_alarm_that_pauses_her_drops_her_reply_and_code_takes_after_the_fresh_one(bench):  # noqa: F811
    whole, engine, _ = run(bench, [F1, F2], asked(F1), ENDS, ENDS, ENDS, alarm=[ALARM_QUIET, ALARM_QUIET, ALARM_FIRES, ALARM_QUIET])
    assert became(whole)[:4] == [(F1, "spoken", None), ("", "dropped", None), (None, "nothing_more", None), (F2, "spoken", "nothing_more")]


@pytest.mark.parametrize("reply, how", [([ENDS], "nothing_more"), ([asked(HELD), asked(HELD + " "), asked(HELD + "  ")], "three_holds")])
def test_ruling_73_in_the_first_part_and_in_an_area_after_it_nothing_more_and_a_hold_do_what_they_did(bench, reply, how):  # noqa: F811
    listed = [*FOUR, "Have you had any made-up chills?"]                          # one is left on the list after the bound
    whole, _, _ = bench(one_question(teaching_patient=patient(6), alba_flags=[flags(*listed)], alba_area=[areas("Skin"), areas()],
                                     alba_question=[asked(Q1), *reply, *map(asked, FOUR), asked(Q2), *reply]))
    assert [p["question"] for p in whole["pairs"]] == [Q1, *FOUR, Q2, *FIXED_TWO]
    assert whole["second_part"]["first_ended"] == how and [(c["area"], c["closed"]) for c in whole["covered"]] == [
        (PRESENTING, "bound"), ("Skin", how)]
    assert all(a["taken_after"] is None for a in whole["attempts"])


def test_ruling_73_the_record_marks_a_taken_question_and_the_files_for_the_doctor_and_the_patient_do_not(bench):  # noqa: F811
    whole, _, _ = run(bench, [F1], ENDS, ENDS)
    taken = [a for a in whole["attempts"] if a["taken_after"]]
    assert [(a["question"], a["taken_after"], a["area"], a["kind"], a["try_n"]) for a in taken] == [(F1, "nothing_more", PRESENTING, CLOSED, 1)]
    unmarked = {**whole, "attempts": [{**a, "taken_after": None} for a in whole["attempts"]]}
    assert interview_files.for_the_doctor(whole) == interview_files.for_the_doctor(unmarked)
    assert interview_files.as_heard(whole) == interview_files.as_heard(unmarked) and F1 in interview_files.as_heard(whole)
