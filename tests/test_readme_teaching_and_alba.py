"""The README says what is built of teaching and of Alba in the owner's
three sentences, letter for letter, in place of the sentence that said
both came later (spec 15.15, ruling 24)."""

from pathlib import Path

README = Path(__file__).resolve().parents[1] / "README.md"
OWNERS = ("Teaching mode, typed: a learner works through a case with a virtual patient, played by the language model from "
          "a scenario fixed beforehand, asks for examination findings, answers three questions and gets feedback matched "
          "against the scenario.",
          "Alba, a computer voice, asks the patient a question that the doctor taps on the live page, after telling the "
          "patient that she is a computer voice; her words never enter the transcript or the note.",
          "Alba's auto mode, her face and spoken teaching come later.")


def test_ruling_24_the_readme_holds_the_owner_s_three_sentences_once_each_and_not_the_old_one():
    text = README.read_text(encoding="utf-8")
    assert all(text.count(sentence) == 1 for sentence in OWNERS)
    assert " ".join(OWNERS) in text                                   # together, in their order, where the old one stood
    assert "Alba and the teaching mode come later." not in text
