"""A question asked again in other words is asked already: rule A2 of run 11b's
gate 2, the owner's ruling of 19:48 UTC on 7 Dec 2026. Leaving out the 63 small
words of the gate and seven more (experience, experienced, experiencing,
notice, noticed, noticing, known), two questions are the same when they hold
exactly the same words, in any order. Only the check of the asked set uses
it. A made voice and a made consultation; no sound."""

from __future__ import annotations

from openconsult.alba import words
from openconsult.alba.checks import Checks
from openconsult.alba.said import ENDED, QUESTION, Part, Said
from openconsult.alba.speaking import SAME_LEAVES_OUT, Handed, Refused, Speaking, asked_key, key_of
from tests.alba_made import MadeVoice, ready, show
from tests.test_live import CAPTURE, room  # noqa: F401 - the fixture
from tests.test_loudness import square

PIECE = square(0.25, rate=48000)
SPEAKER, MIC = "Made speaker", "Made microphone"
# The gate file's 63 small words, as written there (LOGS/STAGE11B_GATE_PAIRS.md), and the seven of rule A2.
GATE_63 = set("""a about am an and any anybody anyone anything are as at be been being by can could did do does feel felt
for from get got had has have i in into is it its may me might my of on or our should so that the there these this those
to us was we were will with would you your yours""".split())
SEVEN = {"experience", "experienced", "experiencing", "notice", "noticed", "noticing", "known"}


def test_rule_A2_leaves_out_the_gate_s_63_small_words_and_the_seven_and_no_word_of_negation_time_or_side():
    assert len(GATE_63) == 63 and SAME_LEAVES_OUT == GATE_63 | SEVEN
    assert not SAME_LEAVES_OUT & {"no", "not", "never", "ever", "recently", "lately", "when", "before", "after", "left",
                                  "right", "sudden", "here"}


def test_rule_A2_joins_had_and_experienced_known_and_not_and_the_same_findings_in_another_order():
    assert asked_key("Have you had any chest pain?") == asked_key("Have you experienced any chest pain?")
    assert asked_key("Do you have any known risk factors for heart disease?") == asked_key(
        "Do you have any risk factors for heart disease?")
    assert asked_key("Have you had fever or chills?") == asked_key("Have you had chills or fever?")
    assert asked_key("Have you noticed any blood in your stool?") == asked_key("Is there any blood in the stool?")


def test_rule_A2_leaves_apart_a_finding_added_sudden_and_a_word_of_time():
    assert asked_key("Do you have high blood pressure or high cholesterol?") != asked_key(
        "Do you have high blood pressure, high cholesterol or diabetes?")
    assert asked_key("Have you had any weakness?") != asked_key("Have you had any sudden weakness?")
    assert asked_key("Have you had any chest pain?") != asked_key("Have you had any chest pain recently?")
    assert asked_key("Is it worse on the left?") != asked_key("Is it worse on the right?")
    # A question of small words alone is the same only as itself.
    assert asked_key("Did you?") != asked_key("Do you?") and asked_key("Did you?") == asked_key("did you")


def _asked_once(r, question):
    """Her rows of one span that asked the question to its end, as a consultation keeps them."""
    said = Said(r.db)
    said.add_span(r.consultation.id, 1, [Part(QUESTION, question, 1, 0, 0.0, 1.0)], began_s=0.5, tail_s=0.5, voice={})
    said.end_span(r.consultation.id, 1, ENDED, ended_s=1.5, at_s=None)
    return said


def test_rule_A2_in_the_asked_set_a_question_in_other_words_is_asked_already_and_its_tap_is_refused_as_now(room):
    r = room()
    checks = Checks(r.db)
    checks.add(speaker=SPEAKER, microphone=MIC, answer="yes", passed=True, tail_s=0.4)
    c = r.consultation
    said = _asked_once(r, "Have you had any chest pain?")
    c.alba = Speaking(c, MadeVoice(), said, True, checks.newest(),
                      check_for=lambda speaker, microphone: checks.newest_for(speaker, microphone, None))
    show(c, 2, ["Have you experienced any chest pain?", "Have you had any chest pain recently?"])
    ready(c)
    assert [q["asked"] for q in c.alba.state()["questions"]] == [True, False]
    refused = c.alba.ask(object(), {"type": "ask", "pass": 2, "place": 0})
    assert isinstance(refused, Refused) and refused.sentence == words.TAP_ASKED          # said why, as now
    c.sound(PIECE)
    assert isinstance(c.alba.ask(object(), {"type": "ask", "pass": 2, "place": 1}), Handed) and CAPTURE
    # The question being spoken is still known by its exact words: only the asked set reads rule A2.
    assert c.alba.open.key == key_of("Have you had any chest pain recently?")
