"""The count of questions fit to speak (spec 15.15, ruling 5; the review
of the plan of run 11a, point 2). The stored assessments of a bench's
calls.db, read only: each question of each reply judged by the app's own
check, fit_to_speak, with the differentials of the same reply. Counted by
distinct question, each under the judgement of its first reply in the
file's order: how many are fit, how many each rule refuses, and how many
each phrase of rule (c) refuses; with examples of each for the private
report. The list of phrases is a draft until the owner has seen it with
these counts."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

from openconsult.alba.fit import ADVISES, PHRASES, REASONS, fit_to_speak

EXAMPLES = 10


def _assessment(raw: str) -> dict | None:
    """The assessment's answer from an engine's raw reply, whichever engine's shape it has."""
    try:
        outer = json.loads(raw)
    except ValueError:
        return None
    for get in (lambda o: o, lambda o: json.loads(o["message"]["content"]),
                lambda o: json.loads(o["choices"][0]["message"]["content"]),
                lambda o: json.loads(next(c["text"] for c in o["content"] if c.get("type") == "text"))):
        try:
            found = get(outer)
            if isinstance(found, dict) and "questions_to_ask" in found:
                return found
        except (KeyError, IndexError, TypeError, ValueError, StopIteration):
            continue
    return None


def replies_of(path: Path) -> list[dict]:
    """The assessments of one calls.db, opened read only, in the order they were stored."""
    connection = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        rows = connection.execute("SELECT reply FROM model_call WHERE job = 'assessment' AND reply IS NOT NULL ORDER BY id").fetchall()
    finally:
        connection.close()
    return [found for (raw,) in rows if (found := _assessment(raw)) is not None]


def count(replies: list[dict]) -> dict:
    judged: dict[str, tuple[bool, str | None, str | None]] = {}
    questions = 0
    for reply in replies:
        names = [d.get("condition") for d in reply.get("differentials") or [] if isinstance(d, dict)]
        for question in reply.get("questions_to_ask") or []:
            if not isinstance(question, str):
                continue
            questions += 1
            if question not in judged:
                fit = fit_to_speak(question, names)
                judged[question] = (fit.ok, fit.reason, fit.phrase)
    by_rule = {reason: [q for q, (ok, r, _) in judged.items() if r == reason] for reason in REASONS}
    by_phrase = {phrase: [q for q, (ok, r, p) in judged.items() if r == ADVISES and p == phrase] for phrase in PHRASES}
    fit = [q for q, (ok, _, _) in judged.items() if ok]
    return {"replies": len(replies), "questions": questions, "distinct": len(judged), "fit": len(fit),
            "by_rule": {r: len(qs) for r, qs in by_rule.items()}, "by_phrase": {p: len(qs) for p, qs in by_phrase.items()},
            "examples": {"fit": fit[:EXAMPLES], **{r: qs[:EXAMPLES] for r, qs in by_rule.items()},
                         **{f"phrase: {p}": qs[:EXAMPLES] for p, qs in by_phrase.items()}}}
