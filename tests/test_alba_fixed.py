"""The fixed shape of Alba's history (15.16, ruling 32, with the details a to
g of the mail of 19 Dec 2026): the problem, the areas it needs, then the
owner's fixed questions, asked by code. Made words only where a test needs a
question of a call."""

import hashlib

import pytest

from openconsult.alba import fixed, history as alba_history, pairs, questions, words
from openconsult.alba.history import CLOSED, OPEN, History
from openconsult.bench import interview, interview_counts
from openconsult.bench.interview import Plan
from tests.fakes import ALARM_FIRES, ALARM_QUIET
from tests.test_alba_history import PATIENT, made
from tests.test_alba_interviews import PRESENTING, Q1, Q2, areas, asked, bench, one_question, said  # noqa: F401

ROUND_SIGNPOST = "I would now like to ask a few routine questions."
SHORT = ["worry", "last"]             # ruling 33
EVERY = ["illnesses", "operations", "medicines", "allergies", "family", "smoking", "alcohol", "work", "home", "cause",
         "worry", "hope", "last"]
FIVE = ["Past illnesses and operations", "Medicines and allergies", "Family history", "Home, work, smoking and alcohol",
        "Ideas, concerns and expectations"]


def ask_all(found, now=0.0):
    spoken = []
    while (question := found.next_fixed()) is not None:
        spoken.append(found.speak_fixed(question, now))
        now += 36.0
        found.answered("A made-up answer.", now)
    return spoken


def test_ruling_32_every_fixed_sentence_is_the_owners_letter_for_letter():
    assert hashlib.sha256(fixed.FILE.read_bytes()).hexdigest() == "5a2035fcf90e37a5a4d7e20b6ede9a3c63750704a4f9b541688870ce3f8e6dab"
    said_by_id = {found.id: found.question for found in fixed.every_question()}
    assert list(said_by_id) == EVERY
    assert said_by_id["medicines"] == "Do you take any medicines regularly, including any you buy yourself?"
    assert said_by_id["allergies"] == "Are you allergic to any medicines?"
    assert said_by_id["worry"] == "Is there anything about this that worries you in particular?"
    assert said_by_id["last"] == "Is there anything else you would like the doctor to know?"


@pytest.mark.parametrize("minutes, ids", [(15, SHORT), (30, EVERY), (45, EVERY), (60, EVERY)])
def test_ruling_32_a_the_short_round_at_15_minutes_and_every_question_at_the_other_times(minutes, ids):
    assert [pair.fixed for pair in ask_all(made(minutes))] == ids


def test_ruling_32_b_the_five_areas_stand_as_covered_and_never_come_from_the_area_call():
    assert [list(fixed.areas(minutes)) for minutes in (30, 45, 60)] == [FIVE] * 3
    found = made(60)
    found.begin()
    found.close_area(alba_history.NOTHING_MORE)
    told = pairs.area_message(found, PATIENT, 0.0).split("AREAS ALBA HAS ALREADY COVERED:\n")[1].split("\n\n")[0]
    assert told == "\n".join(f"- {area}" for area in [PRESENTING, *FIVE])
    assert found.choose(["Family history", "Skin", "Medicines and allergies"]) == ["Family history", "Medicines and allergies"]
    assert found.to_come == ["Skin"] and found.covered == [(PRESENTING, False)]     # told as covered, not kept as it
    found.close_area(alba_history.NOTHING_MORE)
    found.choose(FIVE)
    assert found.current is None


def test_ruling_33_at_15_minutes_only_the_area_of_its_own_two_questions_is_held_and_the_other_four_are_the_models():
    assert list(fixed.areas(15)) == ["Ideas, concerns and expectations"]
    found = made(15)
    told = pairs.area_message(found, PATIENT, 0.0).split("AREAS ALBA HAS ALREADY COVERED:\n")[1].split("\n\n")[0]
    assert told == "- Ideas, concerns and expectations"
    assert found.choose(FIVE) == ["Ideas, concerns and expectations"] and found.to_come == FIVE[:4]


def test_ruling_32_c_a_fixed_question_is_a_pair_marked_fixed_with_its_line_in_the_transcript():
    found = made(15)
    first = ask_all(found)[0]
    assert (first.n, first.fixed, first.kind, first.area) == (1, "worry", fixed.FIXED, "Ideas, concerns and expectations")
    assert pairs.pair_line(first.question) + "\nA made-up answer." in pairs.transcript(found)
    assert found.attempts == [] and found.allowance == {}                  # no call wrote it and no check judged it
    found = made(15)
    found.choose(["Skin"])
    assert found.speak("Have you noticed any made-up rash?", OPEN, 0.0).fixed is None


def test_ruling_32_d_the_signposts_stand_before_the_first_question_asked_of_the_round_and_of_the_worries():
    worries = words.signpost("Ideas, concerns and expectations")
    for minutes, expected in ((15, {"worry": worries}), (60, {"illnesses": ROUND_SIGNPOST, "cause": worries})):
        assert {pair.fixed: pair.signpost for pair in ask_all(made(minutes)) if pair.signpost} == expected


def test_ruling_32_e_a_fixed_question_she_has_asked_already_is_left_out_and_kept_with_the_reason():
    found = made(60)
    found.choose(["General health"])
    found.speak("Do you have any illnesses that are long-term?", OPEN, 0.0)        # the same words, small ones left out
    found.answered("No.", 36.0)
    spoken = ask_all(found, 36.0)
    assert [pair.fixed for pair in spoken] == EVERY[1:] and spoken[0].signpost == ROUND_SIGNPOST   # the first asked has it
    assert found.for_the_doctor()["left_out"] == [
        {"id": "illnesses", "question": "Do you have any long-term illnesses?", "reason": questions.ALREADY_ASKED}]


def test_ruling_32_f_the_seconds_of_the_questions_and_signposts_still_to_come_are_kept_back_from_the_problem_and_its_areas():
    found = made(15)
    assert found.own_share_s() == 675 - 2 * 36 - 6 and made(60).own_share_s() == 2700 - 13 * 36 - 10     # 25 words
    found.choose(["Skin"])
    found.speak("Have you noticed any made-up rash?", OPEN, 0.0)
    found.answered("No.", 50.0)
    assert found.own_share_s() == 675 - 2 * 50 - 6                         # a pair as the history reckons it
    patterns = pairs.lay()
    assert pairs.question_message(found, PATIENT, CLOSED, 568.0).endswith("9 minutes have passed. Aim to finish on time.")
    assert pairs.question_message(found, PATIENT, CLOSED, 569.0).endswith(patterns["time_used"])
    found.end(alba_history.FINISHED, 600.0)
    assert found.ended_after_share is False                                # beside her whole share, the fixed in it
    found.speak_fixed(found.next_fixed(), 600.0)
    found.answered("No.", 650.0)
    assert found.own_share_s() == 675 - 50                                 # its signpost is said
    ask_all(found)
    assert found.own_share_s() == 675
    longer = made(60)
    longer.speak_fixed(longer.next_fixed(), 0.0)
    longer.answered("No.", 50.0)
    assert longer.own_share_s() == 2700 - 12 * 50 - 6                      # the round's is said, the worries' is not


def test_ruling_32_the_wall_hands_over_and_keeps_what_was_not_asked_for_the_doctor():
    found = made(15)
    found.speak_fixed(found.next_fixed(), 880.0)
    found.answered("No.", 916.0)
    assert found.at_wall(916.0)
    found.end(alba_history.WALL, 916.0)
    assert found.for_the_doctor()["fixed_not_reached"] == [q.question for q in fixed.asked_at(15)[1:]]


@pytest.mark.parametrize("minutes, ids", [(15, SHORT), (60, EVERY)])
def test_ruling_32_the_five_parts_in_order_each_fixed_answer_with_the_alarm_alone_then_the_assessment(bench, minutes, ids):  # noqa: F811
    script = one_question(alba_question=[asked(Q1), asked("", True), asked(Q2), asked("", True)],
                          alba_area=[areas("Ideas, concerns and expectations", "Skin"), areas()],
                          teaching_patient=[said("A made-up story.")] + [said("A made-up answer.")] * (2 + len(ids)))
    whole, _, writer = bench(script, plan=Plan(f"c13-t{minutes}-n1", 13, minutes, 1, 13151, interview.REASONING_FIRST))
    plan = whole["plan"]["id"]
    assert [(p["area"], p["fixed"]) for p in whole["pairs"][:2]] == [(PRESENTING, None), ("Skin", None)]
    assert [(p["area"], p["fixed"]) for p in whole["pairs"][2:]] == [(q.area, q.id) for q in fixed.asked_at(minutes)]
    assert [p["fixed"] for p in whole["pairs"][2:]] == ids and whole["hand_over"] == words.hand_over(interview.DOCTOR)
    assert whole["dropped_areas"] == [["Ideas, concerns and expectations"], []]
    names = sorted(chain for (case, chain) in writer.read_all() if case == plan)[-3 * len(ids):]
    assert [name.split("-")[1] for name in names] == ["patient", "alarm", "assessment"] * len(ids)
    assert all(writer.read(plan, name)["together"] is None for name in names)


def test_ruling_32_f_on_the_bench_clock_the_problem_and_its_areas_end_in_time_for_the_fixed_questions(bench):  # noqa: F811
    made_up = [asked(f"Is the made-up ache number {n} worse?") for n in range(40)]
    names = [area for area in words.AREAS if area not in FIVE and area != PRESENTING]
    script = {"alba_question": made_up, "teaching_patient": [said("A made-up story.")] + [said("A made-up answer.")] * 40,
              "alarm": [ALARM_QUIET] * 41}
    script["alba_area"] = [areas(*names), areas(*names), areas()]          # empty once told that her time is used
    whole, engine, _ = bench(script)
    told = [call.user.rsplit("TIME:\n", 1)[1] for call in engine.calls_for("alba_area")]
    assert told[0].endswith("She has time for 2 more areas.") and told[-1] == pairs.lay()["time_used"]
    assert [p["fixed"] for p in whole["pairs"]][-2:] == SHORT and whole["for_the_doctor"]["ended"] == alba_history.FINISHED
    assert whole["ended_at_s"] < whole["share_s"] and whole["for_the_doctor"]["after_share"] is False


def test_ruling_32_the_area_call_failing_twice_is_followed_by_the_fixed_questions_and_kept_as_the_ending(bench):  # noqa: F811
    whole, engine, _ = bench(one_question(alba_area=["not the form", "not the form"]))
    assert [p["fixed"] for p in whole["pairs"]] == [None, *SHORT] and len(engine.calls_for("alba_area")) == 2
    assert whole["for_the_doctor"]["ended"] == alba_history.AREA_FAILED and whole["hand_over"] == words.hand_over(interview.DOCTOR)


def test_ruling_32_c_an_alarm_pauses_her_before_a_fixed_question_which_is_then_asked(bench):  # noqa: F811
    whole, _, _ = bench(one_question(alarm=[ALARM_QUIET, ALARM_QUIET, ALARM_FIRES]))
    assert [(a["place"], a["paused"]) for a in whole["alarms"]] == [(2, True)]
    assert [p["fixed"] for p in whole["pairs"]] == [None, *SHORT]


def test_ruling_32_the_counts_hold_the_questions_a_call_wrote_and_the_fixed_apart(bench):  # noqa: F811
    whole, _, writer = bench(one_question())
    counted = interview_counts.interview_counts(whole, [])
    assert (counted["questions"], counted["fixed"], dict(counted["kind_due"])) == (3, 2, {OPEN: 1})
    assert counted["opened"] == [PRESENTING]
    calls = {"x": [{"kind": "question", "together": "alarm", "after_answer": 1, "both_ms": 900, "wall_ms": 700},
                   {"kind": "area", "together": None, "after_answer": 2, "wall_ms": 600},
                   {"kind": "alarm", "together": None, "after_answer": 3, "wall_ms": 400},
                   {"kind": "assessment", "together": None, "after_answer": 3, "wall_ms": 3000}]}
    wholes = {"x": {"pairs": [{"n": 1}, {"n": 2, "fixed": None}, {"n": 3, "fixed": "medicines"}, {"n": 4, "fixed": "last"}]}}
    assert interview_counts.slot_waits(calls, wholes) == [900] and interview_counts.slot_waits(calls, wholes, fixed=True) == [600, 400]
