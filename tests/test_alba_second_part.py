"""The second part of the presenting problem, its red flags (ruling 37, 19 Dec
2026; mail 21 of run 12b): straight after the first part, up to 4 closed
questions from the red-flag list alone. Made sentences only."""

import pytest

from openconsult.alba import history as alba_history, pairs, words
from openconsult.alba.history import CLOSED, OPEN, PRESENTING
from openconsult.bench import interview_counts
from tests.fakes import reply
from tests.test_alba_flags import F1, F2, HEAD, flags, kinds
from tests.test_alba_history import PATIENT, made
from tests.test_alba_interviews import (ANSWERS, ENDS, FIXED_TWO, PLAN, Q1, Q2, Q3, Q4, areas, asked, bench,  # noqa: F401
                                        labels, one_question, said)

TAIL = "\n\nTHE AREA ALBA IS IN NOW:\n" + PRESENTING
SIX = [Q1, Q2, Q3, Q4, "What were you doing when the made-up ache began?", "Who else at home has the made-up ache?"]
FOUR = ["Has the made-up ache woken you?", "Have you lost any made-up weight?", "Do your made-up feet feel numb?",
        "Have you had a made-up fever?"]
HELD = "Have you had any thoughts of harming yourself?"


def patient(n):
    return [said("A made-up story.")] + [said(f"Made-up answer {i}.") for i in range(1, n + 1)] + ANSWERS


def second(whole):
    return [p["question"] for p in whole["pairs"] if p["second"]]


def test_ruling_37_the_second_part_has_no_signpost_the_kind_closed_and_the_red_flag_list_alone_in_its_order(bench):  # noqa: F811
    whole, engine, writer = bench(one_question(teaching_patient=patient(2), alba_question=[asked(Q1), ENDS, asked(F2), ENDS],
                                               alba_flags=[flags(F1, F2, F1)]))
    assert kinds(writer)[11:18] == ["flags", "list_check", "list_check", "question", "check", "patient", "alarm"]
    first, *rest = engine.calls_for("alba_question")[1:]
    assert HEAD + "- A made-up question?" + TAIL in first.user                        # the first part: the assessment's
    for sent in rest:
        told = TAIL.replace(PRESENTING, words.RED_FLAGS_AREA)                      # its own area name (ruling 51)
        assert HEAD + f"- {F1}\n- {F2}" + told in sent.user and "A made-up question?" not in sent.user
        assert "THE KIND OF QUESTION DUE:\nCLOSED" in sent.user
    assert [(p["question"], p["second"], p["kind"], p["signpost"]) for p in whole["pairs"][:2]] == [
        (Q1, False, OPEN, words.signpost(PRESENTING)), (F2, True, CLOSED, None)]


def test_ruling_37_its_bound_of_4_then_the_alarm_with_the_first_area_call_that_holds_the_pairs_of_both_parts(bench):  # noqa: F811
    whole, engine, writer = bench(one_question(teaching_patient=patient(10), alba_question=[asked(q) for q in SIX + FOUR],
                                               alba_flags=[flags(*FOUR)]))
    assert [p["question"] for p in whole["pairs"]] == SIX + FOUR + FIXED_TWO and second(whole) == FOUR
    assert len(engine.calls_for("alba_question")) == 10                                # each bound with no question call
    assert whole["covered"] == [{"area": PRESENTING, "opened": True, "closed": "bound"}]          # covered once
    assert whole["allowance"] == {PRESENTING: 6}
    assert whole["second_part"] == {"begun": True, "first_ended": "bound", "allowance": 4}
    at = kinds(writer).index("area")
    assert kinds(writer)[at - 1:at + 2] == ["alarm", "area", "assessment"]
    assert writer.read(PLAN.id, labels(writer)[at])["together"] == "alarm"
    sent = engine.calls_for("alba_area")[0].user
    assert all(f"{n}. Alba asked: {q}\n   The patient answered: Made-up answer {n}." in sent for n, q in enumerate(SIX + FOUR, 1))
    assert sent.count("- " + PRESENTING) == 1 and len(engine.calls_for("alba_area")) == 1


@pytest.mark.parametrize("more, how", [([ENDS], "nothing_more"), (["not the form", asked("Tell me more")], "two_failed"),
                                       ([asked(HELD), asked(HELD + " "), asked(HELD + "  ")], "three_holds")])
def test_ruling_37_the_second_part_ends_in_each_way_an_area_ends_and_the_area_call_follows_alone(bench, more, how):  # noqa: F811
    whole, engine, writer = bench(one_question(teaching_patient=patient(2), alba_flags=[flags(F1)],
                                               alba_question=[asked(Q1), ENDS, asked(F1), *more]))
    assert second(whole) == [F1] and whole["covered"] == [{"area": PRESENTING, "opened": True, "closed": how}]
    assert whole["second_part"]["first_ended"] == "nothing_more" and len(engine.calls_for("alba_flags")) == 1
    assert writer.read(PLAN.id, labels(writer)[kinds(writer).index("area")])["together"] is None
    assert whole["for_the_doctor"]["ended"] == alba_history.FINISHED


@pytest.mark.parametrize("answer", ["not the form", reply("{", ended="cut"), flags()])
def test_ruling_37_with_no_list_there_is_no_second_part_and_the_area_call_follows_at_once(bench, answer):  # noqa: F811
    whole, engine, writer = bench(one_question(alba_flags=[answer]))
    at = kinds(writer).index("flags")
    assert kinds(writer)[at:at + 2] == ["flags", "area"] and second(whole) == []
    assert whole["second_part"] == {"begun": False, "first_ended": "nothing_more", "allowance": None}
    assert whole["covered"] == [{"area": PRESENTING, "opened": True, "closed": "nothing_more"}]
    counted = interview_counts.interview_counts(whole, [writer.read(PLAN.id, name) for name in labels(writer)])
    assert (counted["second_part"], len(counted["flags"]), counted["flags"][0]["listed"]) == (0, 1, 0)


def test_ruling_37_after_the_second_part_her_other_areas_are_shown_the_assessments_questions_and_then_the_list():
    found = made()
    found.begin()
    assert found.in_first() and not found.in_second()
    found.speak(Q1, OPEN, 0.0)
    found.answered("Made up.", 36.0)
    found.assessed(["Made-up condition A"], [Q2, F2])
    assert found.first_part_ended(alba_history.NOTHING_MORE, [F1, F2]) and found.current == PRESENTING
    assert found.in_second() and not found.in_first() and found.shown_considered() == [F1, F2]
    found.close_area(alba_history.NOTHING_MORE)
    found.choose([PRESENTING, "Skin"])                        # covered once: the area call cannot open it again
    assert found.current == "Skin" and found.kind_due(36.0) == OPEN and not found.in_second()
    assert found.shown_considered() == [Q2, F2, F1]
    assert HEAD + f"- {Q2}\n- {F2}\n- {F1}\n\n" in pairs.question_message(found, PATIENT, OPEN, 36.0)


@pytest.mark.parametrize("now, allowed", [(216.0, 4), (597.0 - 109, 3), (597.0 - 71, 2)])
def test_rulings_24_28_and_37_its_allowance_is_reckoned_as_an_areas_with_4_as_its_bound(now, allowed):
    found = made(15)                                          # her own share 597 s; pairs of 36 s
    found.begin()
    found.speak(Q1, OPEN, now - 36.0)
    found.answered("Made up.", now)
    assert found.first_part_ended(alba_history.BOUND, FOUR) and not found.bound_reached()
    for n in range(allowed):
        assert not found.bound_reached()
        found.speak(FOUR[n], CLOSED, now)
        found.answered("Made up.", now + 36.0)
    assert found.bound_reached() and found.second_allowance == allowed and alba_history.BOUND_SECOND == 4


def test_9_7_a_first_part_with_no_question_spoken_leaves_the_signpost_to_the_first_red_flag_question():
    found = made()
    found.begin()
    found.first_part_ended(alba_history.TWO_FAILED, [F1, F2])
    assert found.slot_failures == 0
    assert found.speak(F1, CLOSED, 0.0).signpost == words.signpost(PRESENTING)
    assert found.speak(F2, CLOSED, 36.0).signpost is None


def test_ruling_37_the_wait_counts_the_red_flag_call_alone_or_beside_the_alarm_and_calls_sent_together_once():
    alone = [{"kind": "question", "together": "alarm", "after_answer": 5, "both_ms": 900, "wall_ms": 700},
             {"kind": "flags", "together": None, "after_answer": 5, "both_ms": None, "wall_ms": 1100},
             {"kind": "question", "together": None, "after_answer": 5, "both_ms": None, "wall_ms": 500}]
    beside = [{"kind": "alarm", "together": "flags", "after_answer": 6, "both_ms": 1200, "wall_ms": 800},
              {"kind": "flags", "together": "alarm", "after_answer": 6, "both_ms": 1200, "wall_ms": 1190},
              {"kind": "assessment", "together": None, "after_answer": 6, "both_ms": None, "wall_ms": 3000},
              {"kind": "question", "together": None, "after_answer": 6, "both_ms": None, "wall_ms": 500}]
    same = [{"kind": "question", "together": "alarm", "after_answer": 7, "both_ms": 900, "wall_ms": 700},
            {"kind": "question", "together": "alarm", "after_answer": 8, "both_ms": 900, "wall_ms": 700}]
    assert interview_counts.slot_waits({"x": alone + beside + same}) == [2500, 1700, 900, 900]
