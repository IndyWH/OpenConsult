"""The turn of Alba's history without sound (spec 9.2, 9.7, 9.8; 15.16,
rulings 2, 3, 16 and 17; D29; D30; D41; D42; the details of run 12b). Made
words only; nothing a model writes is asserted."""

import time

import pytest

from openconsult.alba import history as alba_history, pairs, words
from openconsult.alba.history import CLOSED, OPEN, History
from openconsult.consult import note
from openconsult.consult.messages import Patient
from openconsult.prompts import loader

PATIENT = Patient(34, "F")


def made(minutes=15, story="I have been tired for three months."):
    found = History(minutes)
    found.story = story
    return found


def test_ruling_16_the_owners_sentences_letter_for_letter():
    assert words.INVITATION == "How can we help you today?"
    assert words.signpost("General health") == "I would now like to ask about your general health."
    assert words.hand_over("Dr Example") == "Thank you. Those are all my questions. Dr Example will take over now."
    assert words.signpost("Urinary") == "I would now like to ask about your waterworks."
    # The seventeen areas are the names of the area call's form, each with the owner's wording.
    assert list(words.AREAS) == loader.form("alba_area")["properties"]["areas"]["items"]["enum"]
    assert words.AREAS["Nerves, head and senses"] == "headaches, your eyesight and your nerves"
    assert words.AREAS["Ideas, concerns and expectations"] == "what you have been thinking about all this"


def test_R11_the_two_calls_open_with_the_patient_line_and_are_built_from_the_frames_and_layout_alone():
    found = made()
    found.assessed(["Made-up condition A"])
    found.choose(["General health"])
    area = pairs.area_message(found, PATIENT, 0.0)
    question = pairs.question_message(found, PATIENT, OPEN, 0.0)
    assert area.startswith("The patient is a 34-year-old woman.\n\nWHAT THE PATIENT SAID FIRST:\nI have been tired")
    assert question.startswith("The patient is a 34-year-old woman.\n\nWHAT THE PATIENT SAID FIRST:\n")
    assert "CONDITIONS BEING CONSIDERED:\n- Made-up condition A" in area and "AREAS ALBA HAS ALREADY COVERED:\n- Ideas, concerns" in area
    assert "QUESTIONS ALBA MAY NOT ASK:\n(none)" in question and "THE AREA ALBA IS IN NOW:\nGeneral health" in question
    assert "THE KIND OF QUESTION DUE:\nOPEN" in question
    line = "TIME:\nThis is a 15 minute consultation. Alba has 11 minutes of it for her questions, and 0 minutes have passed."
    assert line in area and line in question
    # With the patient line and the frame taken away, nothing is left that the layout did not write.
    body = question.split("\n\n", 1)[1]
    for slot in ("story", "pairs", "barred", "conditions", "area", "kind", "time"):
        assert "{" + slot + "}" not in body
    found.speak("How have you been sleeping?", OPEN, 30.0)
    found.answered("Badly, {story} stays", 40.0)       # braces in a reply are never read as a slot
    later = pairs.question_message(found, PATIENT, CLOSED, 40.0)
    assert "1. Alba asked: How have you been sleeping?\n   The patient answered: Badly, {story} stays" in later


def test_mail_13_her_question_call_is_shown_the_newest_assessments_questions_in_order_and_the_area_call_is_not():
    found = made()
    found.choose(["General health"])
    head = "QUESTIONS BEING CONSIDERED:\n"
    assert head + "(none)\n\nTHE AREA ALBA IS IN NOW:\n" in pairs.question_message(found, PATIENT, OPEN, 0.0)
    found.assessed(["Made-up condition A"], ["Is the made-up ache worse at night?", "Has the {area} of it moved?"])
    message = pairs.question_message(found, PATIENT, OPEN, 0.0)
    shown = head + "- Is the made-up ache worse at night?\n- Has the {area} of it moved?\n\nTHE AREA ALBA IS IN NOW:\nGeneral"
    assert "CONDITIONS BEING CONSIDERED:\n- Made-up condition A\n\n" + shown in message      # every one, none reworded
    area = pairs.area_message(found, PATIENT, 0.0)
    assert "QUESTIONS BEING CONSIDERED" not in area and "made-up ache" not in area
    found.assessed(["Made-up condition A"])                    # an assessment that failed: the one before still stands
    assert shown in pairs.question_message(found, PATIENT, OPEN, 0.0)
    found.assessed(["Made-up condition B"], [])                # a whole one with an empty list
    assert head + "(none)\n\n" in pairs.question_message(found, PATIENT, OPEN, 0.0)


def test_ruling_2_open_first_in_each_area_then_closed():
    found = made()
    found.choose(["General health", "Skin"])
    assert found.kind_due(0.0) == OPEN
    found.speak("How has your health been in general?", OPEN, 0.0)
    found.answered("Fine.", 10.0)
    assert found.kind_due(10.0) == CLOSED
    found.close_area(alba_history.NOTHING_MORE)
    assert found.current == "Skin" and found.kind_due(10.0) == OPEN


def test_ruling_25_her_first_area_is_the_presenting_problem_by_code():
    found = made()
    found.begin()
    assert found.current == alba_history.PRESENTING == list(words.AREAS)[0] and found.chosen == []
    assert found.kind_due(0.0) == OPEN and found.signpost() == words.signpost(alba_history.PRESENTING)
    found.close_area(alba_history.NOTHING_MORE)
    assert found.current is None and found.covered == [(alba_history.PRESENTING, False)]
    assert "AREAS ALBA HAS ALREADY COVERED:\n- " + alba_history.PRESENTING in pairs.area_message(found, PATIENT, 0.0)


def test_ruling_2_closed_only_under_a_fifth_of_her_share():
    found = made(15)                   # 675 s less 72 s for the fixed two and 6 s of a signpost: 597 s; a fifth 119.4 s
    found.choose(["Skin"])
    assert found.kind_due(597 - 120) == OPEN
    assert found.kind_due(597 - 119) == CLOSED        # the first question of an area too
    assert alba_history.CLOSED_UNDER == 0.2


@pytest.mark.parametrize("minutes, share", [(15, 11), (30, 22), (45, 33), (60, 45)])
def test_ruling_26_both_calls_are_told_the_whole_time_her_share_and_the_minutes_passed(minutes, share):
    found = made(minutes)
    found.choose(["Skin"])
    for now_s, passed in ((0.0, "0 minutes have passed"), (119.0, "1 minute has passed"), (395.0, "6 minutes have passed")):
        line = (f"TIME:\nThis is a {minutes} minute consultation. Alba has {share} minutes of it for her questions, "
                f"and {passed}. Aim to finish on time.")
        assert line in pairs.area_message(found, PATIENT, now_s) and line in pairs.question_message(found, PATIENT, OPEN, now_s)
    patterns = pairs.lay()
    assert pairs.question_message(found, PATIENT, CLOSED, found.share_s).endswith("TIME:\n" + patterns["time_used"])
    assert pairs.area_message(found, PATIENT, found.share_s).endswith("TIME:\n" + patterns["time_used"])
    assert "{questions}" not in str(patterns) and "more questions" not in str(patterns)   # no count of questions told


def test_ruling_27_the_questions_her_time_allows_from_a_first_guess_of_36_seconds_then_the_pairs():
    found = made(60)                                   # her share 2,700 s less 13 fixed questions and 10 s
    assert alba_history.FIRST_GUESS_S == 36.0 and found.questions_allowed(0) == 61     # 10 questions in 6 minutes
    found.choose(["Skin"])
    found.speak("Have you noticed any rash?", OPEN, 100.0)
    found.answered("No.", 140.0)                       # one pair of 40 s
    assert found.questions_allowed(140.0) == 50
    assert found.questions_allowed(2170.0) == 0 and found.time_counts_used(2170.0)     # rounded down (ruling 28)


def test_ruling_24_a_bound_of_6_in_the_presenting_problem_and_4_in_each_other_area_spoken_questions_alone():
    found = made(60)
    found.begin()
    found.attempt("Is it bad?", "refused", OPEN, found.judge("Is it bad?"))   # refused: does not count
    for n in range(6):
        assert not found.bound_reached()
        found.speak(f"Made-up question {n}?", OPEN if n == 0 else CLOSED, 40.0 * n)
        found.answered("Made-up answer.", 40.0 * n + 36.0)
    assert found.allowance == {alba_history.PRESENTING: 6} and found.bound_reached()
    found.close_area(alba_history.BOUND)
    found.choose(["Skin", "Urinary"])
    found.speak("Have you noticed any made-up rash?", OPEN, 300.0)
    assert found.allowance["Skin"] == 4 and (alba_history.BOUND_PRESENTING, alba_history.BOUND_OTHER) == (6, 4)


def test_ruling_28_at_15_minutes_6_then_told_2_areas_each_with_its_full_bound_and_her_history_ends_inside_her_share():
    found = made(15)               # 675 s less the fixed two and a signpost: 597 s; pairs of 36 s; no time for the story here
    now = 0.0

    def ask(n):
        nonlocal now
        for i in range(n):
            found.speak(f"Made-up question at {now:.0f} s?", OPEN if i == 0 else CLOSED, now)
            found.answered("A made-up answer.", now + 36.0)
            now += 36.0
        assert found.bound_reached()
        found.close_area(alba_history.BOUND)

    found.begin()
    ask(6)
    told = [pairs.area_message(found, PATIENT, now)]
    found.choose(["Skin", "Urinary", "General health", "Joints and muscles"])
    for n in (4, 4, 2):
        ask(n)
        told.append(pairs.area_message(found, PATIENT, now))
    assert found.allowance == {alba_history.PRESENTING: 6, "Skin": 4, "Urinary": 4, "General health": 2}
    assert "Aim to finish on time. She has time for 2 more areas." in told[0]          # 381 s left: 10 questions
    assert "She has time for 1 more area." in told[1] and "She has time for 1 more area." in told[2]   # 93 s left: 2
    assert told[3].endswith("TIME:\n" + pairs.lay()["time_used"])                     # 21 s left: fewer than 2
    assert "She has time" not in pairs.question_message(found, PATIENT, CLOSED, now)   # her question call is not told
    # 2 or 3 questions allowed make 1 area; fewer than 2 count her share as used, and an area then has 2.
    assert found.areas_allowed(597 - 72) == found.areas_allowed(597 - 108) == 1 and found.allowance_at("Skin", 597 - 71) == 2
    assert found.allowance_at("Skin", 597 - 108) == 3 and not hasattr(alba_history, "FAIR_FLOOR")   # gone, not off (R31)
    found.choose([])
    while (question := found.next_fixed()) is not None:
        found.speak_fixed(question, now)
        found.answered("A made-up answer.", now + 36.0)
        now += 36.0
    found.end(alba_history.FINISHED, now)
    assert now == 648.0 < found.share_s and found.ended_after_share is False


def test_D42_the_wall_is_the_whole_intended_time():
    found = made(15)
    assert not found.at_wall(899.0) and found.at_wall(900.0) and found.share_used(675.0)
    found.end(alba_history.WALL, 900.0)
    assert found.for_the_doctor()["ending"] == "The whole intended time was reached."


def test_ruling_23_a_second_failed_try_in_a_slot_closes_the_area_not_her_history():
    found = made()
    found.choose(["Skin", "Urinary"])
    found.attempt("Do you have a rash, itch, or lump?", "refused", OPEN, found.judge("Do you have a rash, itch, or lump?"))
    assert not found.slot_failed_out() and found.barred == ["Do you have a rash, itch, or lump?"]
    found.attempt(None, "failed", OPEN)                # a call that failed is a failed try too (R30)
    assert found.slot_failed_out()
    found.close_area(alba_history.TWO_FAILED)
    assert found.current == "Urinary" and found.ended is None and found.closed_how == {"Skin": "two_failed"}
    assert not found.slot_failed_out() and found.slot_failures == 0
    assert not hasattr(alba_history, "TWO_FAILURES") and "two_failures" not in words.ENDINGS    # gone, not off (R31)
    # A spoken question opens a new slot.
    found.speak("Have you noticed any leaking?", OPEN, 0.0)
    assert found.attempts[-1].try_n == 1 and found.slot_failures == 0


def test_rulings_3_and_18_a_hold_is_not_a_failure_and_three_close_the_area():
    found = made()
    found.choose(["Mood and mental health", "Skin"])
    question = "Have you had any thoughts of harming yourself?"
    verdict = found.judge(question)
    assert verdict.held
    for n in range(3):
        found.attempt(question + " " * n, "held", OPEN, verdict)
        assert not found.slot_failed_out()
    assert found.slot_held_out() and found.held[0] == question and question in found.barred
    found.close_area(alba_history.THREE_HOLDS)
    assert found.current == "Skin" and found.covered == [("Mood and mental health", False)]
    assert found.for_the_doctor()["held"][0] == question


def test_9_7_a_covered_area_named_again_is_dropped_and_the_list_changes():
    found = made()
    found.choose(["General health", "Skin"])
    found.close_area(alba_history.NOTHING_MORE)
    dropped = found.choose(["General health", "Urinary", "Skin"])
    assert dropped == ["General health"] and found.to_come == ["Urinary", "Skin"] and found.current == "Urinary"
    assert found.chosen == [["General health", "Skin"], ["General health", "Urinary", "Skin"]]
    assert found.not_reached() == ["Urinary", "Skin"]


def test_9_8_D41_the_hand_over_shows_what_was_not_reached_held_and_not_answered():
    found = made()
    found.choose(["Skin", "Urinary"])
    found.speak("Have you noticed any rash?", OPEN, 0.0)
    found.answered(None, 10.0)                         # no answer was written
    found.end(alba_history.FINISHED, 10.0)
    shown = found.for_the_doctor()
    assert shown["not_reached"] == ["Urinary"] and shown["no_answer"] == ["Have you noticed any rash?"]
    assert found.hand_over("Dr Example").endswith("Dr Example will take over now.")
    assert "(no answer was written)" in pairs.pairs_text(found, pairs.lay())


def test_9_8_her_history_never_reads_the_clock(monkeypatch):
    def refuse(*args):
        raise AssertionError("the history read the clock")
    for name in ("time", "monotonic", "perf_counter"):
        monkeypatch.setattr(time, name, refuse)
    found = made()
    found.choose(["Skin"])
    found.speak("Have you noticed any rash?", found.kind_due(5.0), 5.0)
    found.answered("No.", 20.0)
    pairs.question_message(found, PATIENT, found.kind_due(20.0), 20.0)
    assert found.pairs[0].seconds == 15.0


def test_ruling_17_D29_the_pair_line_stands_before_each_answer_with_no_number():
    found = made()
    found.choose(["Skin"])
    found.speak("Have you noticed any rash?", OPEN, 0.0)
    found.answered("No rash.", 10.0)
    found.speak("Do you have any itching?", CLOSED, 10.0)
    found.answered(None, 20.0)
    assert pairs.transcript(found) == ("I have been tired for three months.\n"
                                       "[Alba, a computer voice, asked the patient: Have you noticed any rash?]\nNo rash.")
    assert pairs.transcript(found, with_line=False) == "I have been tired for three months.\nNo rash."


def test_D30_her_line_in_the_note_has_no_number_and_cannot_be_cited():
    found = made()
    found.choose(["Skin"])
    found.speak("Have you noticed any rash?", OPEN, 0.0)
    found.answered("No rash.", 10.0)
    turns, text = pairs.note_turns(found)
    assert [turn["n"] for turn in turns] == [0, 1]
    assert ("[0] Patient: I have been tired for three months.\n"
            "[Alba, a computer voice, asked the patient: Have you noticed any rash?]\n[1] Patient: No rash.") in text
    # Her line is no citation: a claim that tried to cite it by its words cites nothing.
    checked = note.check_citations({"subjective": [{"text": "No rash [Alba, a computer voice]", "turns": []}]}, turns)
    assert checked.entries[0]["uncited"]
    assert "[Alba" not in pairs.note_turns(found, with_line=False)[1]


def test_P15_the_note_functions_with_nothing_given_do_what_they_did():
    rows = [{"n": 1, "label": "patient", "text": "one"}, {"n": 2, "label": "patient", "text": "two"},
            {"n": 3, "label": "doctor", "text": "three"}]
    assert note.turns_of(rows) == [{"n": 0, "label": "patient", "text": "one two", "lines": [1, 2]},
                                   {"n": 1, "label": "doctor", "text": "three", "lines": [3]}]
    assert note.turns_text(note.turns_of(rows)) == loader.fill(loader.frame("note"),
                                                               transcript="[0] Patient: one two\n[1] Doctor: three")


@pytest.mark.parametrize("area", list(words.AREAS))
def test_9_7_every_area_has_its_signpost(area):
    assert words.signpost(area).startswith("I would now like to ask about ") and words.signpost(area).endswith(".")
