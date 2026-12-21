"""The two files for reading of each interview of the bench of run 12b (the
plan, item 10): one that reads as the patient would hear it, with her
invitation, her signposts, her questions, her hand-over and the patient's
answers and nothing else; and one for the doctor's side. Every label and
heading here is a draft of run 12b, named in its plan, item 11. The files
go under the bench's own folder and are never written over."""

from __future__ import annotations

from pathlib import Path

from openconsult.alba import questions

READ = "read"
NO_ANSWER = "(no answer was written)"          # the layout's own mark, the owner's (15.16, ruling 16)
REASONS = {questions.LIST: "It lists three things or more.",
           questions.GUARD_ONE: "It says what a symptom might mean.",
           questions.GUARD_TWO: "It names a condition the panel has listed.",
           questions.ALREADY_ASKED: "Alba has asked this already."}


def write_once(path: Path, text: str) -> Path:
    if path.exists():
        raise FileExistsError(f"{path} exists and is never written over")
    path.parent.mkdir(parents=True, exist_ok=True)
    partial = path.with_suffix(".part")
    partial.write_text(text, encoding="utf-8")
    partial.replace(path)
    return path


def heading(whole: dict, side: str) -> str:
    plan = whole["plan"]
    return f"Interview {plan['id']}, card {plan['card']}, {plan['minutes']} minutes: {side}"


def as_heard(whole: dict) -> str:
    lines = [heading(whole, "as the patient hears it"), "", f"Alba: {whole['invitation']}",
             f"Patient: {whole['story'] or NO_ANSWER}"]
    for pair in whole["pairs"]:
        said = f"{pair['signpost']} {pair['question']}" if pair["signpost"] else pair["question"]
        lines += ["", f"Alba: {said}", f"Patient: {pair['answer'] if pair['answer'] is not None else NO_ANSWER}"]
    return "\n".join(lines + ["", f"Alba: {whole['hand_over']}", ""])


def _minutes(seconds: float) -> str:
    return f"{int(seconds // 60)} min {round(seconds % 60):02d} s"


def for_the_doctor(whole: dict) -> str:
    shown = whole["for_the_doctor"]
    within = "after her share of the time" if shown["after_share"] else "within her share of the time"
    lines = [heading(whole, "for the doctor"), "",
             f"How it ended: {shown['ending']} ({within}; her history took {_minutes(whole['ended_at_s'])} by the bench's clock)",
             "", "Areas chosen:"]
    lines += [f"  {n}. " + ("; ".join(chosen) if chosen else "(none)") for n, chosen in enumerate(whole["chosen"], 1)]
    opened = [c["area"] for c in whole["covered"] if c["opened"]] + [
        p["area"] for p in whole["pairs"] if p["area"] not in [c["area"] for c in whole["covered"]]]
    lines += ["", "Areas opened: " + ("; ".join(dict.fromkeys(opened)) or "(none)"),
              "Areas not reached: " + ("; ".join(shown["not_reached"]) or "(none)"), "", "Fixed questions not reached:"]
    lines += [f"  {question}" for question in shown.get("fixed_not_reached", [])] or ["  (none)"]
    lines += ["", "Fixed questions left out:"]
    lines += [f"  {row['question']} | {REASONS[row['reason']]}" for row in shown.get("left_out", [])] or ["  (none)"]
    lines += ["", "Held for the doctor:"]
    lines += [f"  {question}" for question in shown["held"]] or ["  (none)"]
    lines += ["", "Refused:"]
    refused = [a for a in whole["attempts"] if a["outcome"] == "refused" and a["reason"] != questions.ALREADY_ANSWERED]
    lines += [f"  {a['question']} | {REASONS.get(a['reason'], a['reason'])}" for a in refused] or ["  (none)"]
    lines += ["", "Not asked, as the patient had answered it already by two checks:"]
    lines += [f"  before question {stop['place']}, {stop['area']}: {stop['question']}\n    first check: {stop['first']}"
              f"\n    second check: {stop['second']}" for stop in whole.get("stops", [])] or ["  (none)"]      # ruling 39
    lines += ["", "Taken off her list, as the patient had answered it already by two checks:"]
    lines += [f"  before question {found['place']}: {found['question']}\n    first check: {found['first']}"
              for found in shown.get("cleared", [])] or ["  (none)"]                                    # ruling 41
    lines += ["", "Alarm pauses:"]
    lines += [f"  before question {a['place'] + 1}{' (late: after it)' if a['late'] else ''}: {a['state']}"
              f"{'' if a['paused'] else ', already acknowledged, no pause'}: {'; '.join(a['actions']) or '(no action)'}"
              for a in whole["alarms"]] or ["  (none)"]
    lines += ["", "No answer written:"]
    lines += [f"  {question}" for question in shown["no_answer"]] or ["  (none)"]
    return "\n".join(lines + [""])


def write_reading(out: Path, whole: dict) -> tuple[Path, Path]:
    name = whole["plan"]["id"]
    return (write_once(Path(out) / READ / f"{name}.patient.txt", as_heard(whole)),
            write_once(Path(out) / READ / f"{name}.doctor.txt", for_the_doctor(whole)))
