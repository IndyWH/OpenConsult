"""The words of Alba's calls and her line beside each answer (spec 9.3,
9.4; D29; D30; 15.16, ruling 17). Every request of the area call and the
question call is the owner's frame filled by the patterns of
alba.layout.json, the patient line first (R11) and the earlier notes as
8.4 rules; no sentence, heading, label or pattern a model reads is typed
here. The pair line comes from the server's own record of her words,
never from the microphone (R6; 9.4), and it has no number, so no claim
of a note can cite it (D30)."""

from __future__ import annotations

from openconsult.alba import words
from openconsult.alba.history import CLOSED, History
from openconsult.consult import note
from openconsult.consult.messages import Patient, with_background, with_patient
from openconsult.prompts import loader
from openconsult.prompts.loader import fill_once

LAYOUT = "alba"


def lay() -> dict:
    return loader.layout(LAYOUT)


def _rows(rows: list[str], patterns: dict) -> str:
    return "\n".join(rows) if rows else patterns["empty"]


def pairs_text(history: History, patterns: dict) -> str:
    """Every question she spoke with the answer it drew, numbered from 1 in the order she spoke."""
    return _rows([fill_once(patterns["pair"], n=pair.n, question=pair.question, answer=pair.answer)
                  if pair.answer is not None else fill_once(patterns["pair_no_answer"], n=pair.n, question=pair.question)
                  for pair in history.pairs if pair.answered_at_s is not None], patterns)


def _story(history: History, patterns: dict) -> str:
    return history.story if history.story and history.story.strip() else patterns["empty"]


def _conditions(history: History, patterns: dict) -> str:
    return _rows([fill_once(patterns["condition"], condition=name) for name in history.newest], patterns)


def _time(history: History, patterns: dict, now_s: float, used: bool) -> str:
    """The owner's line on time, the same for both calls (ruling 26): the whole time, her share in whole minutes
    rounded down, and the whole minutes passed since the invitation; no count of questions is told to a model."""
    if used:
        return patterns["time_used"]
    minutes = int(now_s // 60)
    passed = patterns["passed_one"] if minutes == 1 else fill_once(patterns["passed_many"], minutes=minutes)
    return fill_once(patterns["time"], total=int(history.intended_s // 60), share=int(history.share_s // 60), passed=passed)


def _sent(message: str, patient: Patient, background: str | None) -> str:
    return with_background(with_patient(message, patient), background)


def area_message(history: History, patient: Patient, now_s: float, background: str | None = None) -> str:
    """The area call's words: the story, the pairs, the conditions, the areas covered and the time (9.7, 1). The areas
    the fixed questions hold stand among the covered from the first call on (ruling 32)."""
    patterns = lay()
    covered = _rows([fill_once(patterns["area"], area=area) for area in history.told_covered()], patterns)
    used = history.time_counts_used(now_s)
    time = _time(history, patterns, now_s, used)
    if not used:                                   # the area call alone is told the areas her time allows (ruling 28)
        areas = history.areas_allowed(now_s)
        time += " " + (patterns["areas_one"] if areas == 1 else fill_once(patterns["areas_many"], areas=areas))
    return _sent(fill_once(loader.frame("alba_area"), story=_story(history, patterns), pairs=pairs_text(history, patterns),
                           conditions=_conditions(history, patterns), covered=covered, time=time), patient, background)


def question_message(history: History, patient: Patient, kind: str, now_s: float, background: str | None = None) -> str:
    """The question call's words: the same, and the questions she may not ask, what the checks found answered, the
    questions considered (the panel's, and the red-flag list after them, as the checks cleared them), the area and the
    kind due (9.2, 3; ruling 41). In the second part of the presenting problem the area is told by a name of its own,
    here alone: under the area's own name she stopped with red flags still on her list (ruling 51)."""
    patterns = lay()
    area = words.RED_FLAGS_AREA if history.in_second() else history.current or patterns["empty"]
    barred = _rows([fill_once(patterns["barred"], question=question) for question in history.barred], patterns)
    considered = _rows([fill_once(patterns["considered"], question=question) for question in history.shown_considered()], patterns)
    answered = _rows([fill_once(patterns["found"], question=stop["question"], reasoning=stop["first"])
                      for stop in history.stops], patterns)             # each earlier stop, in order (ruling 41)
    return _sent(fill_once(loader.frame("alba_question"), story=_story(history, patterns),
                           pairs=pairs_text(history, patterns), barred=barred, answered=answered,
                           conditions=_conditions(history, patterns),
                           considered=considered, area=area,
                           kind=patterns["kind_closed" if kind == CLOSED else "kind_open"],
                           time=_time(history, patterns, now_s, history.share_used(now_s))), patient, background)


def check_message(history: History, patient: Patient, question: str) -> str:
    """The words of both checks of a question she may speak next (ruling 39): the story and the pairs as her question
    call has them, and the question; nothing of what she may not ask, of what is considered, or of the time."""
    patterns = lay()
    return with_patient(fill_once(loader.frame("alba_check"), story=_story(history, patterns),
                                  pairs=pairs_text(history, patterns), question=question), patient)


def pair_line(question: str) -> str:
    return fill_once(lay()["pair_in_transcript"], question=question)


def transcript(history: History, with_line: bool = True) -> str:
    """The text the assessment and the alarm read, as the transcript gives it (R12): the story and each answer a
    line, and with_line her line on its own line before each answer to a question she asked (D29). An answer that
    was not written has no line, and so no line of hers stands before it."""
    lines = [history.story] if history.story and history.story.strip() else []
    for pair in history.pairs:
        if pair.answer is None:
            continue
        lines += ([pair_line(pair.question)] if with_line else []) + [pair.answer]
    return "\n".join(lines)


def note_turns(history: History, with_line: bool = True) -> tuple[list[dict], str]:
    """The note's turns and its words (D30): the story and each answer a turn of the patient's, numbered as the note
    numbers turns, and with_line her line before each answer's turn, with no number, so it cannot be cited."""
    texts = ([history.story] if history.story and history.story.strip() else []) + [
        pair.answer for pair in history.pairs if pair.answer is not None]
    asked = [pair.question for pair in history.pairs if pair.answer is not None]
    rows = [{"n": n, "label": "patient", "text": text} for n, text in enumerate(texts)]
    turns = note.turns_of(rows, starts={row["n"] for row in rows})
    first = len(texts) - len(asked)       # the story's turn has no question before it
    before = {first + i: pair_line(question) for i, question in enumerate(asked)} if with_line else None
    return turns, note.turns_text(turns, before=before)
