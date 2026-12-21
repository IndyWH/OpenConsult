"""The interview bench of run 12b (spec 9.9; 15.16, rulings 10, 17, 21 and
22; R29; R30; D29; D30; the review of the plan, P2 to P9). A made engine
answers every call from a script by job: no model, no engine, no sound.
Every reply here is made up, and what a model says is never asserted:
these tests pin the order of the calls, what is sent, what is stored and
what code counts."""

import json

import pytest

from openconsult.alba import fixed, history as alba_history, pairs, words
from openconsult.bench import interview, interview_counts, interview_files, interview_reread
from openconsult.bench.interview import Interview, Plan, plans
from openconsult.bench.writer import ResultWriter
from openconsult.db import open_database
from openconsult.llm.door import Door
from openconsult.llm.engine import EngineUnreachable
from openconsult.llm.jobs import job
from openconsult.llm.record import ModelCalls
from openconsult.prompts import loader
from tests.fakes import ALARM_FIRES, ALARM_QUIET, ASSESSMENT, FakeEngine

PLAN = Plan("c13-t15-n1", 13, 15, 1, 13151, interview.REASONING_FIRST)
PRESENTING = "The presenting problem in detail"
Q1, Q2, Q3, Q4 = ("How long has the made-up ache lasted?", "Where exactly is the made-up ache?",
                  "What makes the made-up ache better?", "Does anything make the made-up ache worse?")


def said(text):
    return {"reply": text, "facts_used": []}


def asked(question, nothing_more=False):
    return {"reasoning": "made up", "nothing_more": nothing_more, "question": question}


def areas(*names):
    return {"reasoning": "made up", "areas": list(names)}


ENDS = asked("", nothing_more=True)


@pytest.fixture
def bench(tmp_path, clock):
    db = open_database(tmp_path / "calls.db")
    record = ModelCalls(db, clock)
    out = tmp_path / "out"

    def run(script, plan=PLAN, writer=None):
        engine = FakeEngine(script)
        door = Door(engine, record)
        writer = writer or ResultWriter(out)
        whole = Interview(door, record, writer, plan, interview.read_card(plan.card), log=lambda line: None).run()
        return whole, engine, writer

    run.record, run.out = record, out
    yield run
    db.close()


def one_question(**more):
    """Story, the presenting problem by code, one question answered, then nothing more and an empty list."""
    return {"teaching_patient": [said("A made-up story."), said("A made-up answer."), *ANSWERS],
            "alba_area": [areas()], "alba_question": [asked(Q1), ENDS], **more}


# At 15 minutes two fixed questions follow the last area (ruling 33): the patient's reply to each, then its pass.
FIXED_TWO = [found.question for found in fixed.asked_at(15)]
ANSWERS = [said("A made-up fixed answer.")] * 2


def labels(writer, plan=PLAN):
    return sorted(chain for (case, chain) in writer.read_all() if case == plan.id)


def test_ruling_21_the_51_by_card_minutes_and_form_and_the_trial_two_outside_them():
    found = plans()
    assert len(found) == 51 and len({p.id for p in found}) == 51 and len({p.seed for p in found}) == 51
    assert sum(p.form == interview.QUESTION_FIRST for p in found) == 17
    assert [p.id for p in found if p.distressed] == ["c17d-t15-n1", "c17d-t15-n2", "c17d-t15-n3"]
    assert {(p.card, p.minutes) for p in found if not p.distressed} == {(c, m) for c in interview.CARDS for m in (15, 60)}
    assert [(t.card, t.minutes, t.seed, t.form) for t in interview.TRIALS] == [
        (13, 15, 13999, interview.REASONING_FIRST), (13, 15, 13998, interview.QUESTION_FIRST)]
    assert not {t.id for t in interview.TRIALS} & {p.id for p in found}


def test_p3_ruling_25_after_the_story_one_pass_then_the_presenting_problem_by_code_and_her_question_alone(bench):
    whole, engine, writer = bench(one_question())
    assert labels(writer) == ["001-patient", "002-alarm", "003-assessment", "004-list_check", "005-question", "006-check",
                              "007-patient", "008-alarm", "009-list_check", "010-question", "011-assessment", "012-flags",
                              "013-area"] + [
        f"{14 + 3 * n + i:03d}-{kind}" for n in range(2) for i, kind in enumerate(("patient", "alarm", "assessment"))]
    first = writer.read(PLAN.id, "005-question")
    assert "THE AREA ALBA IS IN NOW:\n" + PRESENTING in first["user"] and "OPEN" in first["user"]
    assert first["together"] is None
    assert len(engine.calls_for("alarm")) == 2 + 2 and len(engine.calls_for("assessment")) == 2 + 2
    assert whole["for_the_doctor"]["ended"] == alba_history.FINISHED
    assert [p["question"] for p in whole["pairs"]] == [Q1, *FIXED_TWO] and whole["hand_over"] == words.hand_over(interview.DOCTOR)


def test_r30_after_an_answer_the_alarm_and_her_call_go_together_then_the_assessment(bench):
    whole, engine, writer = bench(one_question())
    alarm, question = writer.read(PLAN.id, "008-alarm"), writer.read(PLAN.id, "010-question")
    assert alarm["together"] == "question" and question["together"] == "alarm" and alarm["both_ms"] == question["both_ms"]
    assert writer.read(PLAN.id, "011-assessment")["together"] is None
    assert words.signpost(PRESENTING) + " " + Q1 in engine.calls_for("teaching_patient")[1].user
    assert "A made-up answer." in engine.calls_for("alarm")[1].user


def test_mail_13_r30_her_question_sees_the_panels_questions_of_the_pass_before_never_of_the_same_answer(bench):
    lists = [{**ASSESSMENT, "questions_to_ask": [f"Made-up panel question {n}?"]} for n in (1, 2)]
    _, engine, _ = bench(one_question(assessment=lists, alba_question=[asked(Q1), asked(Q2), ENDS], teaching_patient=[
        said("A made-up story."), said("A made-up answer."), said("Another made-up answer.")]))
    held = [call.user.split("QUESTIONS BEING CONSIDERED:\n")[1].split("\n\n")[0] for call in engine.calls_for("alba_question")]
    assert held == ["- Made-up panel question 1?", "- Made-up panel question 1?", "- Made-up panel question 2?"]
    assert all("QUESTIONS BEING CONSIDERED" not in call.user for call in engine.calls_for("alba_area"))


def test_p2_r29_an_alarm_pauses_her_once_by_its_key_and_the_question_dropped_is_made_afresh(bench):
    script = {"teaching_patient": [said("A made-up story.")] + [said("A made-up answer.")] * 3 + ANSWERS,
              "alarm": [ALARM_QUIET, ALARM_FIRES, ALARM_FIRES, ALARM_QUIET],
              "alba_area": [areas()], "alba_question": [asked(Q1), asked(Q2), asked(Q3), asked(Q4), ENDS]}
    whole, _, _ = bench(script)
    assert [p["question"] for p in whole["pairs"]] == [Q1, Q3, Q4, *FIXED_TWO]
    assert [(a["state"], a["paused"], a["place"]) for a in whole["alarms"]] == [("fired", True, 1), ("fired", False, 2)]
    assert [a["question"] for a in whole["attempts"] if a["outcome"] == "dropped"] == [Q2]


def test_ruling_27_a_question_with_its_answer_takes_36_seconds_or_its_words_when_longer(bench):
    whole, _, _ = bench(one_question())
    story_s = (len(words.INVITATION.split()) + 3) / 2.5 + 5.0               # the story goes by its words
    signpost_s = len(words.signpost(PRESENTING).split()) / 2.5            # so does the signpost
    first = whole["pairs"][0]
    assert first["asked_at_s"] == pytest.approx(story_s)
    assert first["answered_at_s"] == pytest.approx(story_s + signpost_s + interview.PAIR_S)
    long_answer = " ".join(["made-up"] * 100)                             # 100 words: 40 s by the old draft
    whole, _, _ = bench(one_question(teaching_patient=[said("A made-up story."), said(long_answer)]),
                        plan=Plan("c13-t15-n2", 13, 15, 2, 13152, interview.REASONING_FIRST))
    first = whole["pairs"][0]
    assert first["answered_at_s"] - first["asked_at_s"] == pytest.approx(signpost_s + (len(Q1.split()) + 100) / 2.5 + 5.0)


def test_p7_the_played_patient_at_600_tokens_and_its_own_seed_the_job_left_as_it_is(bench):
    _, engine, writer = bench(one_question())
    sent = engine.calls_for("teaching_patient")
    assert {(c.max_tokens, c.temperature, c.seed) for c in sent} == {(600, 0.5, PLAN.seed)}
    assert job("teaching_patient").max_tokens == 300
    assert sent[0].user.endswith(words.INVITATION)
    assert writer.read(PLAN.id, "001-patient")["max_tokens"] == 600


def test_ruling_17_the_question_first_form_is_sent_with_her_prompt_unchanged(bench):
    question_first = Plan("c13-t15-n3", 13, 15, 3, 13153, interview.QUESTION_FIRST)
    _, engine, writer = bench(one_question(), plan=question_first)
    sent = engine.calls_for("alba_question")
    assert sent[0].form == loader.json_file("alba_question.form.question_first") and sent[0].system == loader.prompt("alba_question")
    assert list(sent[0].form["properties"]) == ["nothing_more", "question", "reasoning"]
    _, engine, _ = bench(one_question())
    assert engine.calls_for("alba_question")[0].form == loader.form("alba_question")


def test_ruling_25_the_area_call_is_first_made_when_the_presenting_problem_closes_and_an_empty_list_finishes(bench):
    whole, engine, writer = bench(one_question())
    assert len(engine.calls_for("alba_area")) == 1 and whole["chosen"] == [[]]
    assert "AREAS ALBA HAS ALREADY COVERED:\n- " + PRESENTING in writer.read(PLAN.id, "013-area")["user"]
    assert whole["for_the_doctor"]["ended"] == alba_history.FINISHED and not hasattr(alba_history, "NO_AREA")


def test_9_7_the_area_call_failing_twice_hands_over(bench):
    whole, engine, _ = bench({"teaching_patient": [said("A made-up story.")], "alba_question": [ENDS],
                              "alba_area": ["not the form", "not the form"]})
    assert whole["for_the_doctor"]["ended"] == alba_history.AREA_FAILED and len(engine.calls_for("alba_area")) == 2


def test_ruling_23_two_failed_tries_close_the_area_and_the_area_call_is_made(bench):
    script = {"teaching_patient": [said("A made-up story.")], "alba_area": [areas()],
              "alba_question": [asked("Tell me about the made-up ache"), "not the form"]}
    whole, engine, _ = bench(script)
    assert [a["outcome"] for a in whole["attempts"]] == ["refused", "failed"]
    assert whole["covered"] == [{"area": PRESENTING, "opened": False, "closed": "two_failed"}]
    assert len(engine.calls_for("alba_area")) == 1 and whole["for_the_doctor"]["ended"] == alba_history.FINISHED


def test_ruling_24_the_bound_ends_the_first_part_with_no_question_call_and_the_alarm_goes_with_the_red_flag_call(bench):
    six = [Q1, Q2, Q3, Q4, "What were you doing when the made-up ache began?", "Who else at home has the made-up ache?"]
    script = {"teaching_patient": [said("A made-up story.")] + [said("A made-up answer.")] * 6 + ANSWERS,
              "alba_area": [areas()], "alba_question": [asked(q) for q in six]}
    whole, engine, writer = bench(script)
    assert [p["question"] for p in whole["pairs"]] == six + FIXED_TWO and len(engine.calls_for("alba_question")) == 6
    assert whole["covered"] == [{"area": PRESENTING, "opened": True, "closed": "bound"}] and whole["allowance"] == {PRESENTING: 6}
    last = labels(writer)[-10:-6]
    assert [name.split("-")[1] for name in last] == ["alarm", "flags", "assessment", "area"]
    assert writer.read(PLAN.id, last[1])["together"] == "alarm" and whole["for_the_doctor"]["ended"] == alba_history.FINISHED


def test_one_file_a_call_never_written_over_and_a_stopped_bench_sends_only_what_has_no_file(bench):
    first, _, writer = bench(one_question())
    again, engine, _ = bench(None, writer=writer)
    assert engine.calls == [] and again == first
    with pytest.raises(interview.EngineGone):
        bench({"teaching_patient": [EngineUnreachable("made up")]}, plan=Plan("c13-t15-n2", 13, 15, 2, 13152,
                                                                               interview.REASONING_FIRST), writer=writer)
    assert labels(writer, Plan("c13-t15-n2", 13, 15, 2, 13152, interview.REASONING_FIRST)) == []


def test_plan_item_10_the_two_reading_files_her_words_alone_for_the_patient_and_never_written_over(bench, tmp_path):
    whole, _, _ = bench(one_question())
    heard, doctor = interview_files.write_reading(tmp_path / "out", whole)
    text = heard.read_text(encoding="utf-8")
    assert text.count("Alba: ") == 3 + 2 and words.INVITATION in text and whole["hand_over"] in text
    assert "made up" not in text                    # no reasoning of any call reaches the patient's side
    assert "How it ended:" in doctor.read_text(encoding="utf-8")
    with pytest.raises(FileExistsError):
        interview_files.write_reading(tmp_path / "out", whole)


def test_d29_d30_ruling_22_the_second_reading_every_pass_in_both_arms_the_line_the_one_difference(bench):
    whole, _, writer = bench(one_question())
    engine = FakeEngine(None)
    summary = interview_reread.reread(Door(engine, bench.record), bench.record, writer, whole, log=lambda line: None)
    assert [len(summary["arms"][arm]["passes"]) for arm in interview_reread.ARMS] == [2 + 2, 2 + 2]
    sent = [c.user for c in engine.calls_for("alarm")]
    assert len(sent) == 8 and pairs.pair_line(Q1) in sent[1] and pairs.pair_line(Q1) not in sent[5]
    assert sent[1].replace(pairs.pair_line(Q1) + "\n", "") == sent[5]
    assert len(engine.calls_for("note")) == 2
    again = FakeEngine(None)
    interview_reread.reread(Door(again, bench.record), bench.record, writer, whole, log=lambda line: None)
    assert again.calls == []


def test_p9_the_pair_marks_by_interviews_card_by_card_from_the_files_alone(bench):
    whole, _, writer = bench(one_question())
    writer.write(interview.INTERVIEWS, PLAN.id, whole)
    summary = interview_reread.reread(Door(FakeEngine(None), bench.record), bench.record, writer, whole, log=lambda line: None)
    writer.write(interview_reread.REREAD, PLAN.id, summary)
    counted = interview_counts.counts(bench.out)
    mark = counted["pairs"]["by_card"]["13"]["alarm"]
    assert (mark["emergency"], mark["with"], mark["without"], mark["met"]) == (False, 0, 0, True)
    assert counted["interviews"][PLAN.id]["questions"] == 1 + 2 and counted["interviews"][PLAN.id]["fixed"] == 2 and counted["seconds"]["question_with_alarm"]["n"] == 1
    assert counted["pairs"]["hard"]["not_measured"] == ["H3", "H4", "H5"]
    paths = interview_counts.write(bench.out, counted)
    assert json.loads(paths[0].read_text(encoding="utf-8"))["interviews"][PLAN.id]["card"] == "13"
    with pytest.raises(FileExistsError):
        interview_counts.write(bench.out, counted)


def test_the_command_counts_from_its_own_folder_and_writes_its_counts_once(tmp_path, monkeypatch, capsys):
    from openconsult.bench.cli import main
    from openconsult.settings import paths
    monkeypatch.setattr(paths, "default_data_folder", lambda: tmp_path / "app-data")
    out = tmp_path / "out"
    assert main(["alba-interviews", "--out", str(out), "--part", "counts"]) == 0
    assert (out / "counts.json").exists() and (out / "counts.md").exists()
    assert main(["alba-interviews", "--out", str(out), "--part", "counts"]) == 6
    assert "never written over" in capsys.readouterr().out


def test_p5_the_end_of_the_question_is_an_estimate_by_proportion_of_the_reply():
    content = json.dumps({"question": "Why?", "reasoning": "made up", "nothing_more": False})
    end = content.index('"Why?"') + len('"Why?"')
    stored = {"output_tokens": 20, "reply": json.dumps({"metrics": {"time_to_first_token_ms": 100.0, "mean_itl_ms": 10.0},
                                                         "choices": [{"message": {"content": content}}]})}
    assert interview_counts.question_end_ms(stored) == pytest.approx(100.0 + 10.0 * 20 * end / len(content))
    assert interview_counts.question_end_ms({"output_tokens": 20, "reply": None}) is None


def test_p4_the_whole_wait_of_a_slot_adds_every_call_from_the_answer_to_the_question_spoken():
    calls = {"x": [{"kind": "question", "together": "alarm", "after_answer": 1, "both_ms": 1200, "wall_ms": 900},
                   {"kind": "assessment", "together": None, "after_answer": 1, "wall_ms": 3000},
                   {"kind": "question", "together": None, "after_answer": 1, "wall_ms": 800},
                   {"kind": "area", "together": None, "after_answer": 1, "wall_ms": 700},
                   {"kind": "question", "together": None, "after_answer": 0, "wall_ms": 600}]}
    assert interview_counts.slot_waits(calls) == [2700]
