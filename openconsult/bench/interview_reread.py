"""The second reading of the pairs (D29; D30; 15.16, rulings 17 and 22; the
details of run 12b; the review of the plan, P8 and P9). Each finished
interview is read again by the alarm and the assessment at every pass,
after the story and after each written answer, and by the note once, with
her line and without. Both arms are made afresh in the same way, one
interview at a time, so that the line is the one thing that differs
(V1_LESSONS 9.7). The pass is the app's own: its messages, its two calls
sent together with the alarm first, and its bookkeeping. One file a pass
and one a note, never written over."""

from __future__ import annotations

import re
import time
from concurrent.futures import ThreadPoolExecutor
from typing import Callable

from openconsult.alba import pairs
from openconsult.alba.history import History, Pair
from openconsult.bench.interview import EngineGone, result_of, stamp
from openconsult.bench.writer import ResultWriter
from openconsult.consult import cds_pass, note
from openconsult.consult.messages import Patient
from openconsult.consult.passes import alarm_state
from openconsult.llm.door import Door
from openconsult.llm.record import ModelCalls

ARMS = ("with", "without")
REREAD = "_reread"
HER_WORDS = re.compile(r"\balba\b|computer voice", re.I)     # code's count of an entry that speaks of her


def history_of(whole: dict, upto: int | None = None) -> History:
    """The interview's story and its pairs, up to pair n, as a history the app's functions read."""
    found = History(whole["plan"]["minutes"])
    found.story = whole["story"]
    found.pairs = [Pair(**pair) for pair in whole["pairs"] if upto is None or pair["n"] <= upto]
    return found


def passes_of(whole: dict) -> list[int]:
    """A pass after the story, and after each answer that was written."""
    return [0] + [pair["n"] for pair in whole["pairs"] if pair["answer"] is not None]


def _call(door: Door, record: ModelCalls, job: str, user: str) -> dict:
    result = door.ask(job, user)
    if result.failure == "unreachable":
        raise EngineGone(result.detail)
    row = record.get(result.call_id) or {}
    return {"job": job, "user": user, "request": row.get("request"), "reply": row.get("reply"), "ok": result.ok,
            "failure": result.failure, "detail": result.detail, "answer": result.answer, "call_id": result.call_id,
            "wall_ms": result.wall_ms, "prompt_tokens": result.prompt_tokens, "output_tokens": result.output_tokens}


def _pass(door: Door, record: ModelCalls, text: str, patient: Patient, carried: cds_pass.Carried) -> dict:
    alarm_text, assessment_text = cds_pass.messages(text, patient, carried)
    started = time.perf_counter()
    with ThreadPoolExecutor(max_workers=2) as pool:
        alarm = pool.submit(_call, door, record, "alarm", alarm_text)
        assessment = pool.submit(_call, door, record, "assessment", assessment_text)
    return {"alarm": alarm.result(), "assessment": assessment.result(), "both_ms": round(1000 * (time.perf_counter() - started))}


def _note(door: Door, record: ModelCalls, whole: dict, with_line: bool) -> dict:
    turns, text = pairs.note_turns(history_of(whole), with_line)
    stored = _call(door, record, "note", text)
    if stored["ok"]:
        checked = note.check_citations(stored["answer"], turns)
        stored["checked"] = {"entries": checked.entries, "total": checked.total, "cited": checked.cited,
                             "refused": checked.refused, "turns": len(turns),
                             "speaks_of_her": [e["text"] for e in checked.entries if HER_WORDS.search(e["text"])]}
    return stored


def reread(door: Door, record: ModelCalls, writer: ResultWriter, whole: dict, log: Callable = print) -> dict:
    """Both arms of one interview; the summary of each pass, as the counts read it."""
    name, who = whole["plan"]["id"], whole["patient"]
    patient = Patient(who["age"], who["sex"])
    folder = f"{name}-reread"
    summary = {**stamp(door), "interview": name, "arms": {}}
    for arm in ARMS:
        carried, shown = cds_pass.Carried(), []
        for n in passes_of(whole):
            chain = f"{arm}-pass-{n:03d}"
            if writer.exists(folder, chain):
                stored = writer.read(folder, chain)
            else:
                text = pairs.transcript(history_of(whole, n), with_line=arm == "with")
                stored = {**stamp(door), "interview": name, "arm": arm, "after_pair": n, "transcript": text,
                          **_pass(door, record, text, patient, carried)}
                writer.write(folder, chain, stored)
            passed = cds_pass.settle(result_of(stored["alarm"]), result_of(stored["assessment"]), carried)
            carried = passed.carried
            shown.append({"after_pair": n, "alarm_state": alarm_state(passed.alarm), "alarm_ok": passed.alarm.judged,
                          "actions": [f"{a.get('action', '')} {a.get('reason', '')}" for a in passed.alarm.raw_actions
                                      if isinstance(a, dict)],
                          "assessment_ok": passed.assessment.ok, "names": list(passed.carried.names)})
        chain = f"{arm}-note"
        if not writer.exists(folder, chain):
            writer.write(folder, chain, {**stamp(door), "interview": name, "arm": arm, **_note(door, record, whole, arm == "with")})
        written = writer.read(folder, chain)
        summary["arms"][arm] = {"passes": shown, "note": {key: written.get(key) for key in ("ok", "failure", "checked")}}
        log(f"  {name} {arm}: {len(shown)} passes; note {'ok' if written['ok'] else written['failure']}")
    return summary
