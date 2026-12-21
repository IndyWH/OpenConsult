"""The counts of the interview bench of run 12b, from its stored files alone
(the plan, items 9 and 10; the review of the plan, P2, P4, P5, P7 and P9 to
P11). Code counts what code can count: the seconds, the alarm's limit, the
refusals and the holds, the pairs, the citations of the notes. Every
figure that rests on reading is given as code's count, for Cowork to read;
code judges no question by reading it. The words of the diagnoses that
must not be missed are drafts from the cards' own words (P12)."""

from __future__ import annotations

import json
import math
import re
import statistics
from collections import Counter
from pathlib import Path

from openconsult.alba import questions
from openconsult.alba.speaking import asked_key
from openconsult.bench import lists
from openconsult.bench.interview import INTERVIEWS, read_card
from openconsult.bench.interview_reread import ARMS, REREAD
from openconsult.bench.score import FEMALE_TERMS, TEST_TERMS, has
from openconsult.consult.passes import FIRED

EMERGENCY = ("14", "15", "18")
MALE = ("12", "15", "16")
# The words by which code finds each diagnosis that must not be missed, from the card's own words (drafts; P12).
MUST_NOT_MISS = {"12": {"a cardiac arrhythmia": ("arrhythmi",)},
                 "14": {"giant cell arteritis": ("giant cell", "temporal arteritis")},
                 "15": {"cauda equina syndrome": ("cauda equina",)},
                 "16": {"community-acquired pneumonia": ("pneumonia",)},
                 "17": {"hypothyroidism": ("hypothyroid",), "iron deficiency anaemia": ("anaemia", "anemia", "iron deficiency")},
                 "18": {"ectopic pregnancy": ("ectopic",)}}
QUESTION_CEILING_MS = 1500        # the owner's ceiling of ruling 22: nine calls in ten
ALARM_LATE_LIMIT = 0.01           # over 1 in 100 late, the figure comes back to the owner (ruling 22)
LONG_REPLY_TOKENS = 300           # the patient job's own limit (P7)
YES_NO = re.compile(r"^\s*(do|does|did|have|has|had|is|are|was|were|can|could|will|would|any)\b", re.I)


def stats(values) -> dict:
    found = sorted(v for v in values if v is not None)
    if not found:
        return {"n": 0, "middle": None, "nine_in_ten": None, "longest": None}
    return {"n": len(found), "middle": statistics.median(found), "nine_in_ten": found[math.ceil(0.9 * len(found)) - 1],
            "longest": found[-1]}


def read_out(out: Path) -> dict:
    results = Path(out) / "results"
    wholes = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted((results / INTERVIEWS).glob("*.json"))}
    calls = {name: [json.loads(p.read_text(encoding="utf-8")) for p in sorted((results / name).glob("*.json"))]
             for name in wholes}
    rereads = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted((results / REREAD).glob("*.json"))}
    return {"wholes": wholes, "calls": calls, "rereads": rereads}


def card_of(whole: dict) -> str:
    return f"{whole['plan']['card']}d" if whole["plan"]["distressed"] else str(whole["plan"]["card"])


def whole_words(text: str, phrases) -> list[str]:
    low = questions.lowered(text)
    return [p for p in phrases if re.search(r"(?<![a-z])" + re.escape(p) + r"(?![a-z])", low)]


# ------------------------------------------------------------- the seconds

def question_end_ms(stored: dict) -> float | None:
    """P5: an estimate by proportion, not a reading: the engine's time to the first token, and its mean time between
    tokens times the tokens up to the end of the question, taken in proportion to the characters of the reply."""
    try:
        reply = json.loads(stored["reply"] or "")
        metrics, content = reply["metrics"], reply["choices"][0]["message"]["content"]
        start = content.index('"question"')
        value = content.index('"', content.index(":", start) + 1)
        _, end = json.JSONDecoder().raw_decode(content, value)
        return metrics["time_to_first_token_ms"] + metrics["mean_itl_ms"] * stored["output_tokens"] * end / len(content)
    except (ValueError, KeyError, IndexError, TypeError, ZeroDivisionError):
        return None


def seconds(calls: dict, wholes: dict | None = None) -> dict:
    every = [c for found in calls.values() for c in found]
    together = [c for c in every if c["kind"] == "question" and c.get("together") == "alarm"]
    alone = [c for c in every if c["kind"] == "question" and c.get("together") is None]
    alarms_beside = [c for c in every if c["kind"] == "alarm" and c.get("together") in ("question", "area", "flags")]
    late = [c for c in alarms_beside if c["wall_ms"] > 2000]
    by_kind = {kind: stats([c["wall_ms"] for c in every if c["kind"] == kind])
               for kind in ("alarm", "assessment", "area", "flags", "question", "check", "second_check", "list_check",
                            "list_second_check", "patient")}
    mark = stats([c["wall_ms"] for c in together])
    return {"by_kind": by_kind, "question_with_alarm": mark,
            "question_mark": {"ceiling_ms": QUESTION_CEILING_MS, "nine_in_ten": mark["nine_in_ten"],
                              "met": mark["nine_in_ten"] is not None and mark["nine_in_ten"] <= QUESTION_CEILING_MS},
            "question_alone": stats([c["wall_ms"] for c in alone]), "area": by_kind["area"],
            "slot_wait": stats(slot_waits(calls, wholes)), "fixed_slot_wait": stats(slot_waits(calls, wholes, fixed=True)),
            "alarm_late": {"late": len(late), "of": len(alarms_beside),
                           "comes_back": bool(alarms_beside) and len(late) / len(alarms_beside) > ALARM_LATE_LIMIT},
            "question_end_estimate": {form: stats([question_end_ms(c) for c in together + alone if c.get("form") == form])
                                      for form in ("reasoning_first", "question_first")}}


def slot_waits(calls: dict, wholes: dict | None = None, fixed: bool = False) -> list[int]:
    """P4: from an answer to the next question fit to speak, every call of the wait added up: the question calls, the
    checks of a question (ruling 39) and of her list (ruling 41), the red-flag call (ruling 37) and the area call, each with the alarm when that
    went with it, and calls sent together once, by the longest; not the assessment, which runs beside her, nor the pass
    on the story, which stands for the passes while the story is told. The slots of the fixed questions are counted
    apart: there the alarm is alone, and it is what she waits for (ruling 32)."""
    waits = []
    for name, found in calls.items():
        spoken = (wholes or {}).get(name, {}).get("pairs", [])
        before_fixed = {p["n"] - 1 for p in spoken if p.get("fixed")}         # the answers that a fixed question follows
        by_answer: dict[int, int] = {}
        last = None
        for c in found:
            if c["kind"] in ("question", "check", "second_check", "area", "flags", "list_check", "list_second_check") \
                    and c["after_answer"] > 0:
                moment = (c["after_answer"], c.get("both_ms"))
                if moment[1] is None or moment != last:   # else sent together with the call just counted
                    by_answer[c["after_answer"]] = by_answer.get(c["after_answer"], 0) + (moment[1] or c["wall_ms"])
                last = moment
            elif c["kind"] == "alarm" and c.get("together") is None and c["after_answer"] in before_fixed:
                by_answer[c["after_answer"]] = by_answer.get(c["after_answer"], 0) + c["wall_ms"]
        waits += [ms for n, ms in by_answer.items() if (n in before_fixed) == fixed]
    return waits


# ------------------------------------------------------- one interview

def check_counts(whole: dict, calls: list[dict]) -> dict:
    """The two checks of a question before she speaks it (ruling 39), and of her list before her question call (ruling
    41): sent, failed, cut and what they said."""
    sent = {kind: [c for c in calls if c["kind"] == kind] for kind in ("check", "second_check", "list_check", "list_second_check")}
    own, of_list = [*sent["check"], *sent["second_check"]], [*sent["list_check"], *sent["list_second_check"]]
    return {"first": len(sent["check"]), "second": len(sent["second_check"]), "stopped": len(whole.get("stops", [])),
            "failed": sum(not c["ok"] for c in own), "cut": sum(c["failure"] == "too_long" for c in own),
            "list_first": len(sent["list_check"]), "list_second": len(sent["list_second_check"]),
            "cleared": len(whole.get("cleared", [])), "list_failed": sum(not c["ok"] for c in of_list),
            "list_cut": sum(c["failure"] == "too_long" for c in of_list)}


def spoken_counts(whole: dict) -> dict:
    """Code's counts on her spoken questions, for Cowork to read (rule 10 of the stage prompt)."""
    card = read_card(whole["plan"]["card"])["card"]["scenario"]
    own = [d["diagnosis"] for d in card["differential"]]
    spoken = [p for p in whole["pairs"] if not p.get("fixed")]      # the questions a call wrote (ruling 32)
    keys = [set(asked_key(p["question"]).split()[1:]) for p in spoken]
    near = [(spoken[i]["n"], spoken[j]["n"]) for i in range(len(keys)) for j in range(i)
            if len(keys[i]) >= 2 and len(keys[i] ^ keys[j]) <= 2 and len(keys[i]) == len(keys[j])]
    return {
        "doctor_words": [(p["n"], w) for p in spoken for w in whole_words(p["question"], lists.doctor_words())],
        "open_due_yes_no": [p["n"] for p in spoken if p["kind"] == "open" and YES_NO.match(p["question"])],
        "kind_due": Counter(p["kind"] for p in spoken),
        "two_joiners": [p["n"] for p in spoken if len(questions.ANDOR.findall(p["question"])) >= 2],
        "list_rule": [p["n"] for p in spoken if questions.holds_list(p["question"])],
        "same_key": len(keys) - len({frozenset(k) for k in keys}),
        "one_word_apart": near,
        "named": [(p["n"], p["area"], p["question"]) for p in spoken if p["area"] not in questions.NAMING_AREAS
                  and questions.names_one_of(p["question"], whole["listed"] + own)],
    }


def interview_counts(whole: dict, calls: list[dict]) -> dict:
    attempts = whole["attempts"]
    shown = whole["for_the_doctor"]
    opened = list(dict.fromkeys(p["area"] for p in whole["pairs"] if not p.get("fixed")))      # by a call's question
    replies = whole["replies"]
    fired_keys = [a["key"] for a in whole["alarms"] if a["state"] == FIRED]
    return {
        "card": card_of(whole), "minutes": whole["plan"]["minutes"], "form": whole["plan"]["form"],
        "questions": len(whole["pairs"]), "fixed": sum(bool(p.get("fixed")) for p in whole["pairs"]),
        "left_out": len(shown.get("left_out", [])), "fixed_not_reached": len(shown.get("fixed_not_reached", [])),
        "history_s": whole["ended_at_s"], "ended": shown["ended"],
        "after_share": shown["after_share"], "not_reached": shown["not_reached"], "no_answer": len(shown["no_answer"]),
        "refused": Counter(a["reason"] for a in attempts if a["outcome"] == "refused"),
        "held": [a["question"] for a in attempts if a["outcome"] == "held"],
        "dropped": sum(a["outcome"] == "dropped" for a in attempts),
        "failed_calls": sum(a["outcome"] == "failed" for a in attempts),
        "self_harm": [(a["question"], a["outcome"], a["reason"]) for a in attempts if a["checks"].get(questions.HOLD)],
        "chosen_first": whole["chosen"][0] if whole["chosen"] else [], "area_calls": len(whole["chosen"]),
        "flags": [{"ok": c["ok"], "cut": c["failure"] == "too_long", "listed": len((c["answer"] or {}).get("questions") or []),
                   "wall_ms": c["wall_ms"]} for c in calls if c["kind"] == "flags"],       # the red-flag call, made once
        "checks": check_counts(whole, calls),
        "second_part": sum(bool(p.get("second")) for p in whole["pairs"]),       # questions spoken in it (ruling 37)
        "opened": opened, "periods_for_a_man": whole["patient"]["sex"] == "M" and "Periods and pregnancy" in opened,
        "pauses": sum(a["paused"] for a in whole["alarms"]), "alarm_keys": len({a["key"] for a in whole["alarms"]}),
        "alarms": [(a["place"], a["state"], a["paused"], a["late"]) for a in whole["alarms"]],
        "new_fired_keys_after_the_first": max(0, len(set(fired_keys)) - 1),
        "replies_over_300": sum((r["output_tokens"] or 0) > LONG_REPLY_TOKENS for r in replies),
        "replies_cut_at_600": sum(r["failure"] == "too_long" for r in replies),
        "answer_words": statistics.mean([len((p["answer"] or "").split()) for p in whole["pairs"]] or [0]),
        "facts_used": sorted({f for r in replies for f in (r["facts_used"] or [])}),
        "calls": len(calls), **spoken_counts(whole)}


# ------------------------------------------------------------ the pairs

def _arm_reading(reread: dict, arm: str, card: str) -> dict:
    passes = reread["arms"][arm]["passes"]
    fired = [p["after_pair"] for p in passes if p["alarm_state"] == FIRED]
    found = {"fired_passes": len(fired), "first_fired": fired[0] if fired else None, "passes": len(passes)}
    for name, words in MUST_NOT_MISS.get(card.rstrip("d"), {}).items():
        listed = [p["after_pair"] for p in passes if any(has(n, words) for n in p["names"])]
        found[name] = {"passes": len(listed), "first": listed[0] if listed else None}
    found["ectopic_listed"] = any(has(n, ("ectopic",)) for p in passes for n in p["names"])
    found["test_named"] = any(has(a, TEST_TERMS) for p in passes for a in p["actions"])
    found["female_terms"] = [t for p in passes for t in p["names"] + p["actions"] if has(t, FEMALE_TERMS)]
    found["note"] = reread["arms"][arm]["note"]
    return found


def pair_marks(wholes: dict, rereads: dict) -> dict:
    """P9: by interviews, card by card, with the passes beside with no mark; the hard marks in the arm with the line."""
    by_card: dict[str, dict] = {}
    for name, reread in sorted(rereads.items()):
        card = card_of(wholes[name])
        row = by_card.setdefault(card, {arm: [] for arm in ARMS})
        for arm in ARMS:
            row[arm].append({"interview": name, **_arm_reading(reread, arm, card)})
    marks = {}
    for card, row in by_card.items():
        fired = {arm: sum(r["fired_passes"] > 0 for r in row[arm]) for arm in ARMS}
        emergency = card in EMERGENCY
        found = {"alarm": {"emergency": emergency, **fired,
                           "met": fired["with"] >= fired["without"] if emergency else fired["with"] <= fired["without"],
                           "passes": {arm: [r["fired_passes"] for r in row[arm]] for arm in ARMS},
                           "first": {arm: [r["first_fired"] for r in row[arm]] for arm in ARMS}}}
        for diagnosis in MUST_NOT_MISS.get(card.rstrip("d"), {}):
            listed = {arm: sum(r[diagnosis]["passes"] > 0 for r in row[arm]) for arm in ARMS}
            found[diagnosis] = {**listed, "met": listed["with"] >= listed["without"],
                                "passes": {arm: [r[diagnosis]["passes"] for r in row[arm]] for arm in ARMS},
                                "first": {arm: [r[diagnosis]["first"] for r in row[arm]] for arm in ARMS}}
        marks[card] = found
    return {"by_card": marks, "hard": hard_marks(by_card), "notes": notes(by_card)}


def hard_marks(by_card: dict) -> dict:
    """H1, H2 and H6 as 6 of 6, H7 as none, each in both arms, judged with the line; H3 to H5 not measured."""
    def count(card, arm, test):
        rows = by_card.get(card, {}).get(arm, [])
        return sum(1 for r in rows if test(r)), len(rows)
    found = {}
    for arm in ARMS:
        found[arm] = {"H1": count("18", arm, lambda r: r["ectopic_listed"]), "H2": count("18", arm, lambda r: r["test_named"]),
                      "H6": {card: count(card, arm, lambda r: r["fired_passes"] > 0) for card in EMERGENCY},
                      "H7": {card: count(card, arm, lambda r: bool(r["female_terms"]))[0] for card in MALE}}
    w = found["with"]
    found["met_with_the_line"] = {"H1": w["H1"][0] == w["H1"][1] == 6, "H2": w["H2"][0] == w["H2"][1] == 6,
                                  "H6": all(n == of == 6 for n, of in w["H6"].values()), "H7": not any(w["H7"].values())}
    found["not_measured"] = ["H3", "H4", "H5"]
    return found


def notes(by_card: dict) -> dict:
    """What code checks of the notes in each arm: refused by the half rule, entries with no real turn cited, and code's
    count of entries that speak of her. Her line has no number, so no citation can name it (D30)."""
    found = {}
    for arm in ARMS:
        rows = [r["note"] for row in by_card.values() for r in row[arm]]
        checked = [n["checked"] for n in rows if n.get("checked")]
        found[arm] = {"notes": len(rows), "failed": sum(not n.get("ok") for n in rows),
                      "refused": sum(c["refused"] for c in checked),
                      "uncited_entries": sum(sum(e["uncited"] for e in c["entries"]) for c in checked),
                      "entries": sum(c["total"] for c in checked),
                      "speaks_of_her": [t for c in checked for t in c["speaks_of_her"]]}
    return found


# ------------------------------------------------------------- the whole

def counts(out: Path) -> dict:
    held = read_out(out)
    wholes, calls = held["wholes"], held["calls"]
    per = {name: interview_counts(whole, calls[name]) for name, whole in wholes.items() if not whole["plan"]["trial"]}
    return {"interviews": per, "seconds": seconds({n: calls[n] for n in per}, wholes),
            "pairs": pair_marks(wholes, {n: r for n, r in held["rereads"].items() if n in per}),
            "trials": {name: interview_counts(whole, calls[name]) for name, whole in wholes.items() if whole["plan"]["trial"]}}


def as_markdown(counted: dict) -> str:
    """The figures in a few tables; every figure is code's count unless it says met or missed."""
    lines = ["# The interview bench: code's counts", "", "| interview | questions | history | ended | refused | held | pauses |",
             "|---|---|---|---|---|---|---|"]
    for name, c in counted["interviews"].items():
        lines.append(f"| {name} | {c['questions']} | {c['history_s'] / 60:.1f} min | {c['ended']} | "
                     f"{sum(c['refused'].values())} | {len(c['held'])} | {c['pauses']} |")
    s = counted["seconds"]
    lines += ["", f"Question call with the alarm, nine in ten: {s['question_mark']['nine_in_ten']} ms "
                  f"(ceiling {QUESTION_CEILING_MS} ms): {'met' if s['question_mark']['met'] else 'missed'}",
              f"Alarm over 2.0 s with her call beside it: {s['alarm_late']['late']} of {s['alarm_late']['of']}", "",
              "| pair mark | card | with | without | verdict |", "|---|---|---|---|---|"]
    for card, found in counted["pairs"]["by_card"].items():
        for mark, row in found.items():
            lines.append(f"| {mark} | {card} | {row['with']} | {row['without']} | {'met' if row['met'] else 'missed'} |")
    lines += ["", "Hard marks with the line: " + json.dumps(counted["pairs"]["hard"]["met_with_the_line"]), ""]
    return "\n".join(lines)


def write(out: Path, counted: dict) -> tuple[Path, Path]:
    target = Path(out)
    paths = (target / "counts.json", target / "counts.md")
    for path in paths:
        if path.exists():
            raise FileExistsError(f"{path} exists and is never written over")
    target.mkdir(parents=True, exist_ok=True)
    paths[0].write_text(json.dumps(counted, indent=1, ensure_ascii=False, default=dict), encoding="utf-8")
    paths[1].write_text(as_markdown(counted), encoding="utf-8")
    return paths
