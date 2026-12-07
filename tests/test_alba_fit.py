"""Fit to speak (spec 15.15, ruling 5; R7; 9.2, step 4; the owner's word
of 1 Dec 2026 in the review of the plan of run 11a, point 2): code decides,
rule by rule, on the words as the panel shows them: one sentence by v1's
own rules, a question whose mark is never added, none of the twelve
phrases (thirteen until ruling 21 took "diagnos" out), and no name of a
differential of the same pass. Made questions."""

from __future__ import annotations

import pytest

from openconsult.alba.fit import (ADVISES, DIAGNOSIS, FIT, MAX_CHARS, MIN_WORDS, ONE_SENTENCE, PHRASES, QUESTION, Fit,
                                  fit_to_speak)


def test_ruling_5_and_21_the_lists_are_v1_s_carried_without_you_have_or_diagnos_twelve_phrases_three_words_two_hundred_characters():
    assert PHRASES == ("you should", "it's probably", "it is probably", "don't worry", "do not worry", "try not to worry",
                       "nothing to worry", "likely", "i think you", "recommend", "you need to take", "it sounds like")
    assert "you have" not in PHRASES and "diagnos" not in PHRASES and (MIN_WORDS, MAX_CHARS) == (3, 200)


@pytest.mark.parametrize("question", [
    "Where exactly is the pain?",
    "Have you had any pain in your chest when you walk uphill?",
    "Do you have a cough?",                                         # "you have" is no longer a reason (the owner's word)
    "Has anyone diagnosed asthma in the past?",                     # nor "diagnos" (ruling 21): a past diagnosis is asked about
    "  Does   the pain   spread to your arm?  ",                     # spaces are not a sentence
])
def test_ruling_5_a_plain_question_for_the_patient_is_fit(question):
    assert fit_to_speak(question, ["Unstable angina"]) == FIT


@pytest.mark.parametrize("question", [
    "Ask about chest pain. Does it spread?",                        # a full stop inside
    "Any fever? Any rigors?",                                        # two questions
    "Is it worse at night; does it wake you?",                       # a semicolon
    "Any red flags!?",
    "Any pain (for example in the arm)?",                           # a bracket: the 486 lesson of v1
    "Any pain [left arm]?",
    "Any pain?",                                                     # under three words before the mark
    "Is " + "the pain very bad " * 12 + "?",                         # over 200 characters
    "Is the pain\nworse at night?",                                  # a line break
    "",
    None,
])
def test_ruling_5_rule_a_one_sentence_as_v1_s_lay_wording(question):
    assert fit_to_speak(question) == Fit(False, ONE_SENTENCE)


@pytest.mark.parametrize("question", [
    "Ask whether the pain spreads to the arm",
    "Check for a history of reflux.",
    "Any history of reflux!",
])
def test_ruling_5_rule_b_a_question_ends_with_its_mark_and_none_is_added(question):
    assert fit_to_speak(question) == Fit(False, QUESTION)


@pytest.mark.parametrize("question, phrase", [
    ("Do you think you should see a specialist?", "you should"),
    ("It's probably nothing, is it worse when you lie down?", "it's probably"),
    ("It’s probably muscular, does it hurt to press?", "it's probably"),       # the curly apostrophe is the same
    ("Would you like me to say don't worry about it?", "don't worry"),
    ("Is it likely that you were near someone unwell?", "likely"),
    ("Did a doctor recommend a scan?", "recommend"),
    ("Does it sound like it sounds like burning?", "it sounds like"),
    ("Do I THINK YOU are breathless at rest?", "i think you"),
])
def test_ruling_5_rule_c_nothing_that_advises_reassures_or_interprets(question, phrase):
    assert fit_to_speak(question) == Fit(False, ADVISES, phrase)


def test_ruling_5_rule_d_no_name_of_a_differential_of_the_same_pass_as_a_run_of_whole_words():
    names = ["Unstable angina", "Pulmonary embolism", "GORD"]
    assert fit_to_speak("Has anyone told you that you had unstable angina?", names) == Fit(False, DIAGNOSIS)
    assert fit_to_speak("Any history of a pulmonary   embolism?", names) == Fit(False, DIAGNOSIS)
    assert fit_to_speak("Do you get gord after meals?", names) == Fit(False, DIAGNOSIS)
    assert fit_to_speak("Is the pain anginal in nature?", names) == FIT                # not a whole word
    assert fit_to_speak("Has anyone told you that you had unstable angina?", []) == FIT   # another pass's names do not count
    # The reason is the first rule that fails, and nothing of the name is kept with it.
    assert fit_to_speak("Do you recommend unstable angina?", names) == Fit(False, ADVISES, "recommend")
    assert fit_to_speak("Has anyone told you that you had unstable angina?", names).phrase is None
