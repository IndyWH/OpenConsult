"""The played patient's first account in the interview bench (chip 13; 15.16,
ruling 68): it tells every fact the card marks open, by a prompt of the
bench's own; every later reply is the patient job of teaching as it is.
Every reply here is made up: these tests pin what is sent and stored."""

import hashlib

from openconsult.alba import words
from openconsult.bench import interview
from openconsult.llm.jobs import JOBS, job
from openconsult.prompts import loader
from openconsult.teaching import frames
from tests.test_alba_interviews import ANSWERS, PLAN, bench, one_question  # noqa: F401 - the fixture of the bench

OWNERS_WORDS = "d97e24cb64a8d4ce86750b7965213c6cdd38b96b912852ebde3aee92e4eff520"


def told(text, *facts):
    return {"reply": text, "facts_used": list(facts)}


def test_ruling_68_the_first_account_goes_by_the_bench_s_prompt_and_every_later_reply_by_the_job_s(bench):  # noqa: F811
    assert hashlib.sha256(interview.STORY_PROMPT.read_bytes()).hexdigest() == OWNERS_WORDS
    _, engine, _ = bench(one_question())
    first, *later = engine.calls_for("teaching_patient")
    assert first.system == interview.story_prompt() and first.user.endswith(words.INVITATION)
    assert len(later) == 3 and {call.system for call in later} == {loader.prompt("teaching_patient")}


def test_ruling_68_a_first_account_that_fails_is_asked_again_by_the_same_prompt(bench):  # noqa: F811
    whole, engine, _ = bench(one_question(teaching_patient=["not the form", told("A made-up story.", 1), told("A made-up answer."), *ANSWERS]))
    assert [call.system == interview.story_prompt() for call in engine.calls_for("teaching_patient")] == [True, True, False, False, False]
    assert whole["story"] == "A made-up story." and whole["story_facts"] == [1]


def test_ruling_68_the_message_form_and_values_of_the_first_account_are_the_played_patient_s_own(bench):  # noqa: F811
    _, engine, writer = bench(one_question())
    first, second = engine.calls_for("teaching_patient")[:2]
    scenario = interview.read_card(PLAN.card)["card"]["scenario"]
    assert first.user == frames.patient_message(scenario, [], words.INVITATION)
    assert first.form == second.form == loader.form("teaching_patient")
    assert [(c.max_tokens, c.temperature, c.seed) for c in (first, second)] == [(600, 0.5, PLAN.seed)] * 2
    assert writer.read(PLAN.id, "001-patient")["job"] == "teaching_patient"


def test_ruling_68_no_job_of_the_app_and_no_file_of_the_prompts_folder_holds_the_new_prompt():
    story = interview.story_prompt()
    assert interview.STORY_PROMPT.parent == loader.FOLDER.parent / "bench"
    assert all(loader.prompt(found.prompt) != story for found in JOBS.values())
    assert job("teaching_patient").prompt == "teaching_patient" and job("teaching_patient").max_tokens == 300
    assert all(story not in path.read_text(encoding="utf-8") for path in loader.FOLDER.iterdir() if path.is_file())


def test_ruling_68_the_facts_the_story_used_are_in_the_record_and_a_story_never_written_used_none(bench, tmp_path):  # noqa: F811
    whole, _, writer = bench(one_question(teaching_patient=[told("A made-up story.", 2, 1), told("A made-up answer.", 3), *ANSWERS]))
    assert whole["story"] == "A made-up story." and whole["story_facts"] == [2, 1] and whole["story_prompt_sha256"] == OWNERS_WORDS
    again, engine, _ = bench(None, writer=writer)
    assert engine.calls == [] and again["story_facts"] == [2, 1]
    other = interview.ResultWriter(tmp_path / "other")
    whole, _, _ = bench(one_question(teaching_patient=["not the form", "not the form", told("A made-up answer.", 3), *ANSWERS]), writer=other)
    assert whole["story"] == "" and whole["story_facts"] == []
