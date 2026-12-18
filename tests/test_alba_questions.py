"""The checks on a question of Alba's own (spec 9.2, step 4; 15.16, rulings
1 to 4 and 18 to 20; R7; R28). Each rule is pinned by one test named with
its ruling, on the examples of the spec and on made sentences; no stored
question is here."""

import hashlib

from openconsult.alba import questions
from openconsult.alba.questions import (ALREADY_ASKED, GUARD_ONE, GUARD_TWO, HOLD, LIST, check, holds_list)

AREA = "General health"


def test_rulings_18_19_22_the_three_lists_are_the_owners_bytes():
    from openconsult.bench import lists
    expected = {questions.LISTS / "self_harm.txt": "a2ac179257f28030ef640be753e4fb8f582ce0f23f0847eacaeef1d647a1182e",
                questions.LISTS / "guard_one.txt": "fdfbd8edbd50ee0d542827146e240cf2a5be557ae7f399516c9fb777b846b50f",
                lists.FOLDER / "doctor_words.txt": "d48654b90e62301ff5ee4e06cd2619287ef82da01356ad705283f7381073d58e"}
    for path, digest in expected.items():
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest, path.name
    assert "self-harm" in questions.self_harm_wordings() and "red flag" in questions.guard_one_phrases()
    assert "risk factors" in lists.doctor_words()


def test_15_15_ruling_15_the_fit_check_is_first_and_its_reason_stands():
    # Not a question: the fit check's rule two, whatever else the words hold.
    assert check("Do you smoke", AREA).reason == "question"
    # A list in brackets: the fit check's rule one is the reason, not the list.
    verdict = check("Have you had (any) weight loss, fevers, or sweats?", AREA)
    assert verdict.reason == "one_sentence" and verdict.checks[LIST] == "list" and verdict.refused
    # Rule four with the newest assessment's names, outside the two naming areas.
    assert check("Has anyone told you that you have Made-up condition A?", AREA, ["Made-up condition A"]).reason == "diagnosis"
    assert check("How have you been sleeping lately?", AREA).ok


def test_rulings_1_and_20_a_list_of_three_is_refused_a_natural_pair_passes():
    # Ruling 1's example, and a natural pair with no comma.
    assert check("Have you noticed any changes in your weight, skin, or hair?", AREA).reason == LIST
    assert check("Have you had any made-up aching or made-up itching?", AREA).ok
    # Ruling 20: an aside is not counted; the wrong refusal and the miss Cowork named stand as the rule is.
    assert not holds_list("Have you noticed any changes in your bowel habits, such as diarrhoea or constipation?")
    assert holds_list("Have you had any sudden, severe chest pain or fainting?")
    assert not holds_list("Do you have any pain in your back, side, or when urinating?")
    # Made sentences: a comma before a new clause splits the stretches; A, B and C in one stretch is a list.
    assert not holds_list("Do you smoke, and do you drink alcohol?")
    assert holds_list("Do you get headaches, dizziness and blurred vision?")
    assert not holds_list("Have you had a cough recently?")


def test_ruling_19_guard_one_refuses_what_a_symptom_might_mean():
    assert check("Do you have any symptoms of coeliac disease, such as bloating?", AREA).reason == GUARD_ONE
    assert check("Have you had anything that might be a red flag for you?", AREA).checks[GUARD_ONE] == "red flag"
    assert check("Is there any chance you could be pregnant?", AREA).ok
    assert check("Have you noticed anything that seems to point to the cause?", AREA).reason == GUARD_ONE


def test_ruling_4_guard_two_and_rule_four_give_way_in_the_two_naming_areas_alone():
    newest, listed = ["Coeliac disease"], ["Coeliac disease", "Made-up anaemia"]
    # The owner's word of 18 Dec 2026 on item 17.1: in Family history and in Past illnesses she may name a condition
    # the panel is considering.
    family = check("Has anyone in your family had coeliac disease?", "Family history", newest, listed)
    assert family.ok
    assert check("Have you ever had made-up anaemia?", "Past illnesses and operations", newest, listed).ok
    # In another area rule four refuses the newest names, and guard two every name listed so far.
    assert check("Has anyone in your family had coeliac disease?", "Stomach and bowels", newest, listed).reason == "diagnosis"
    assert check("Have you been told you have made-up anaemia?", AREA, newest, listed).reason == GUARD_TWO
    # The other checks hold in the two areas as everywhere.
    assert check("Has anyone in your family had cancer, diabetes, or heart disease?", "Family history").reason == LIST


def test_R28_ruling_41_a_question_she_has_spoken_is_refused_in_other_order():
    spoken = ["Have you noticed any made-up specks in your stools?"]
    assert check("Any made-up specks in your stools, have you noticed?", AREA, spoken=spoken).reason == ALREADY_ASKED
    assert check("Have you had any made-up specks in your stools?", AREA, spoken=spoken).reason == ALREADY_ASKED  # had = noticed
    assert check("Have you noticed any made-up specks in your urine?", AREA, spoken=spoken).ok


def test_rulings_3_and_18_a_question_about_self_harm_is_held_not_refused():
    held = check("Have you had any thoughts of harming yourself?", "Mood and mental health")
    assert not held.ok and held.held and not held.refused and held.checks[HOLD] == "harming"
    assert check("Have you ever felt that life isn’t worth living?", "Mood and mental health").held   # curly apostrophe
    for plain in ("Has anyone in your family died of sudden cardiac death?", "Is this the worst headache of your life?",
                  "Do you take any painkillers?", "Have you had any harmful drinking in the past?"):
        assert check(plain, AREA).ok, plain
    # The hold is the last check (P11): a list about self-harm is refused as a list, and its wording is still known.
    listed = check("Have you felt low, hopeless or suicidal?", "Mood and mental health")
    assert listed.reason == LIST and listed.refused and listed.checks[HOLD] == "suicidal"
