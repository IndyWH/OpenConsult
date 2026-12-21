"""Her list cleared by the two checks, and what they found told to her
(ruling 41, 21 Dec 2026; mail 28 of run 12b). A made engine answers each
check by the question it reads. Made sentences only; what a model says is
the bench's to count."""

import hashlib

import pytest

from openconsult.alba import pairs, questions
from openconsult.alba.history import OPEN
from openconsult.bench import interview, interview_counts, interview_files
from openconsult.bench.interview import Interview
from openconsult.bench.writer import ResultWriter
from openconsult.db import open_database
from openconsult.llm.door import Door
from openconsult.llm.record import ModelCalls
from openconsult.prompts import loader
from tests.fakes import ASSESSMENT, FakeEngine, reply
from tests.test_alba_flags import F1, F2, HEAD, flags, kinds
from tests.test_alba_history import PATIENT, made
from tests.test_alba_interviews import ENDS, PLAN, PRESENTING, Q1, Q2, Q3, asked, labels, one_question

PANEL = ASSESSMENT["questions_to_ask"][0]          # the made assessment lists it after every answer
REFUSED = "Do you have a rash, itch, or lump?"
CHECKS = ("alba_check", "alba_second_check")
ANSWERED_HEAD = "WHAT A CHECK FOUND THE PATIENT HAS ALREADY ANSWERED:\n"


class ByQuestion(FakeEngine):
    """Each check is answered by the question it reads: answered, with its made reason, for those found; not answered
    for any other. A bad reply given for a job and a question is used once, in place of that."""

    def __init__(self, script, found=None, bad=None):
        super().__init__(script)
        self.found, self.bad = dict(found or {}), dict(bad or {})

    def chat(self, call):
        if call.job not in CHECKS:
            return super().chat(call)
        self.calls.append(call)
        question = call.user.rsplit("\n", 1)[1]
        item = self.bad.pop((call.job, question), None) or {
            "reasoning": self.found.get(question, "Made-up: not answered."), "answered": question in self.found}
        return reply(item) if isinstance(item, (dict, str)) else item

    def checked(self, job, question):
        return sum(1 for call in self.calls_for(job) if call.user.rsplit("\n", 1)[1] == question)


@pytest.fixture
def lists_bench(tmp_path, clock):
    db = open_database(tmp_path / "calls.db")
    record = ModelCalls(db, clock)
    runs = []

    def run(script, found=None, bad=None):
        engine = ByQuestion(script, found, bad)
        runs.append(engine)
        writer = ResultWriter(tmp_path / f"out{len(runs)}")              # each run its own folder: nothing is taken up
        whole = Interview(Door(engine, record), record, writer, PLAN, interview.read_card(PLAN.card), log=lambda line: None).run()
        return whole, engine, writer

    yield run
    db.close()


def shown(call):
    return call.user.split(HEAD)[1].split("\n\nTHE AREA ALBA IS IN NOW:\n")[0]


def test_ruling_41_the_words_are_cowork_s_trial_words_and_the_layout_has_the_line_of_a_finding():
    for data, key, digest in (
            (loader.prompt_bytes("alba_question"), "alba_question", "9a7559264e771ed85b385e73298696beb29a49a563020acebbe9a57079729a4a"),
            ((loader.FOLDER / "alba_question.frame.txt").read_bytes(), "alba_question.frame",
             "f64dcf8272d1449e545e06b2c9e2b4882a198fb63682515eba3f02bd4bef5d2c"),
            (loader.json_bytes("alba.layout"), "alba.layout", "c8eadd627cbe3fdfe37dd16449cd71e39b99aae48672bc41b58afe1ee168d3d5")):
        assert hashlib.sha256(data).hexdigest() == digest == loader.APPROVED_BYTES[key]
    assert pairs.lay()["found"] == "- {question} Found: {reasoning}"


def test_ruling_41_the_new_part_holds_each_earlier_stop_in_order_and_the_empty_form_with_none():
    found = made()
    found.begin()
    assert ANSWERED_HEAD + "(none)\n\nCONDITIONS BEING CONSIDERED:\n" in pairs.question_message(found, PATIENT, OPEN, 0.0)
    verdict = found.judge(Q2)
    found.stopped(Q2, OPEN, verdict, "Made-up reason one.", "Made-up reason two.")
    found.stopped(Q3, OPEN, found.judge(Q3), "Made-up {reason} three.", "Made-up reason four.")    # braces stay as they are
    message = pairs.question_message(found, PATIENT, OPEN, 0.0)
    assert (f"QUESTIONS ALBA MAY NOT ASK:\n- {Q2}\n- {Q3}\n\n" + ANSWERED_HEAD +
            f"- {Q2} Found: Made-up reason one.\n- {Q3} Found: Made-up {{reason}} three.\n\nCONDITIONS BEING CONSIDERED:\n") in message
    assert "reason two" not in message and "reason four" not in message                  # the first check's reasoning alone


def test_ruling_41_a_listed_question_both_checks_call_answered_leaves_the_part_from_then_on_and_is_not_checked_again(lists_bench):
    whole, engine, _ = lists_bench(one_question(alba_question=[asked(Q1), asked(Q2), ENDS]),
                                   found={PANEL: "Made-up: the story says it."})
    calls = engine.calls_for("alba_question")
    assert len(calls) == 3 and all(shown(call) == "(none)" for call in calls)
    assert engine.checked("alba_check", PANEL) == 1 and engine.checked("alba_second_check", PANEL) == 1
    assert whole["cleared"] == [{"area": PRESENTING, "place": 1, "question": PANEL, "first": "Made-up: the story says it."}]
    assert [p["question"] for p in whole["pairs"]][:2] == [Q1, Q2] and whole["stops"] == []


def test_ruling_41_one_not_found_answered_is_checked_again_once_a_new_answer_has_come_and_not_on_the_same_answers(lists_bench):
    whole, engine, _ = lists_bench(one_question(alba_question=[asked(Q1), asked(REFUSED), asked(Q2), ENDS]))
    calls = engine.calls_for("alba_question")
    assert len(calls) == 4 and all(shown(call) == f"- {PANEL}" for call in calls)
    assert engine.checked("alba_check", PANEL) == 3                       # with 0, 1 and 2 answers; not again after the refusal
    assert engine.checked("alba_second_check", PANEL) == 0 and whole["cleared"] == []
    assert [a["outcome"] for a in whole["attempts"]][:3] == ["spoken", "refused", "spoken"]


@pytest.mark.parametrize("bad, cut", [("not the form", 0), (reply("{", ended="cut"), 1), ({"reasoning": "made up"}, 0)])
@pytest.mark.parametrize("which", CHECKS)
def test_ruling_41_a_failed_a_cut_and_an_empty_check_leave_the_question_in_and_are_counted(lists_bench, which, bad, cut):
    whole, engine, writer = lists_bench(one_question(alba_question=[asked(Q1), asked(Q2), ENDS]),
                                        found={PANEL: "Made-up: answered."}, bad={(which, PANEL): bad})
    calls = engine.calls_for("alba_question")
    assert shown(calls[0]) == f"- {PANEL}" and shown(calls[1]) == "(none)"           # read again with the next answer
    assert [found["place"] for found in whole["cleared"]] == [2]
    counted = interview_counts.check_counts(whole, [writer.read(PLAN.id, name) for name in labels(writer)])
    assert (counted["list_failed"], counted["list_cut"], counted["cleared"]) == (1, cut, 1)


def test_ruling_41_the_red_flag_list_cleared_to_nothing_gives_no_second_part_counted_apart_from_no_list(lists_bench):
    found = {F1: "Made-up: the first answer says it.", F2: "Made-up: the story says it."}
    whole, engine, _ = lists_bench(one_question(alba_flags=[flags(F1, F2)]), found=found)
    assert whole["second_part"]["begun"] is False and whole["second_cleared"] is True
    assert [c["question"] for c in whole["cleared"]] == [F1, F2] and len(engine.calls_for("alba_area")) == 1
    assert all(F1 not in shown(call) for call in engine.calls_for("alba_question"))
    for script in ({"alba_flags": [flags()]}, {"alba_flags": ["not the form"]}):              # an empty list; no list
        whole, _, _ = lists_bench(one_question(**script), found=found)
        assert whole["second_part"]["begun"] is False and whole["second_cleared"] is False


def test_ruling_41_a_red_flag_question_left_on_the_list_keeps_the_second_part_with_it_alone(lists_bench):
    whole, engine, writer = lists_bench(one_question(alba_question=[asked(Q1), ENDS, asked(F2), ENDS], alba_flags=[flags(F1, F2)]),
                                   found={F1: "Made-up: the first answer says it."})
    assert whole["second_part"]["begun"] is True and whole["second_cleared"] is False
    assert shown(engine.calls_for("alba_question")[2]) == f"- {F2}"
    read = [c["after_answer"] for c in (writer.read(PLAN.id, name) for name in labels(writer))
            if c["kind"] == "list_check" and c["user"].endswith("\n" + F2)]
    assert read == [1, 2]                                  # with the red-flag list, then not again until her next answer
    assert [(p["question"], p["second"]) for p in whole["pairs"][:2]] == [(Q1, False), (F2, True)]


def test_ruling_41_the_record_and_the_doctors_file_hold_each_question_taken_out_once(lists_bench):
    found = {PANEL: "Made-up reason one.", F1: "Made-up reason two."}
    whole, _, _ = lists_bench(one_question(alba_question=[asked(Q1), ENDS], alba_flags=[flags(F1, PANEL)]), found=found)
    assert whole["cleared"] == [{"area": PRESENTING, "place": 1, "question": PANEL, "first": "Made-up reason one."},
                                {"area": PRESENTING, "place": 2, "question": F1, "first": "Made-up reason two."}]
    assert whole["for_the_doctor"]["cleared"] == [{key: row[key] for key in ("place", "question", "first")} for row in whole["cleared"]]
    text = interview_files.for_the_doctor(whole)
    part = text.split("Taken off her list, as the patient had answered it already by two checks:\n")[1].split("\n\n")[0]
    assert part == f"  before question 1: {PANEL}\n    first check: Made-up reason one.\n  before question 2: {F1}\n    first check: Made-up reason two."
    assert text.count(F1) == 1 and F1 not in interview_files.as_heard(whole)
    assert "by two checks:\n  (none)\n" in interview_files.for_the_doctor({**whole, "for_the_doctor": {**whole["for_the_doctor"], "cleared": []}})


def test_ruling_41_r30_the_alarm_first_the_checks_beside_it_her_question_when_they_are_back_then_the_assessment(lists_bench):
    _, engine, writer = lists_bench(one_question(alba_question=[asked(Q1), asked(Q2), ENDS]), found={PANEL: "Made-up."})
    names = labels(writer)
    assert kinds(writer)[:12] == ["patient", "alarm", "assessment", "list_check", "list_second_check", "question", "check",
                                  "patient", "alarm", "question", "assessment", "check"]
    batch = [writer.read(PLAN.id, name) for name in names[3:6]]               # before her first question: no alarm (P3)
    assert [c["together"] for c in batch] == [None, None, None] and len({c["both_ms"] for c in batch}) == 1
    assert all(c["list_ms"] <= c["both_ms"] for c in batch)
    order = [call.job for call in engine.calls]
    first_question = order.index("alba_question")
    assert order.index("alba_check") < first_question and order.index("alba_second_check") < first_question
    alarm, question = writer.read(PLAN.id, names[8]), writer.read(PLAN.id, names[9])          # after an answer, nothing to read
    assert (alarm["together"], question["together"], alarm["both_ms"]) == ("question", "alarm", question["both_ms"])


def test_ruling_41_after_an_answer_the_list_goes_beside_the_alarm_and_the_slot_is_counted_once(lists_bench):
    whole, engine, writer = lists_bench(one_question(alba_question=[asked(Q1), asked(Q2), ENDS]))
    assert kinds(writer)[6:12] == ["patient", "alarm", "list_check", "question", "assessment", "check"]
    batch = [writer.read(PLAN.id, name) for name in labels(writer)[7:10]]
    assert [c["together"] for c in batch] == ["question", "alarm", "alarm"] and len({c["both_ms"] for c in batch}) == 1
    sent = engine.calls
    second_question = [i for i, call in enumerate(sent) if call.job == "alba_question"][1]
    read = [i for i, call in enumerate(sent) if call.job == "alba_check" and call.user.endswith("\n" + PANEL)]
    assert read[1] < second_question < [i for i, call in enumerate(sent) if call.job == "assessment"][2]
    calls = {"x": [writer.read(PLAN.id, name) for name in labels(writer)]}
    own = writer.read(PLAN.id, labels(writer)[11])
    assert interview_counts.slot_waits(calls)[0] == batch[0]["both_ms"] + own["wall_ms"]
    assert questions.ALREADY_ANSWERED not in [a["reason"] for a in whole["attempts"]]
