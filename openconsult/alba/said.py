"""The record of Alba's words (spec 15.15, ruling 4; 9.4; the details of
run 11a): for each thing she spoke in a consultation, the exact words
sent to the speaker, where they came from, when they began and ended on
the recording's own clock, whether she was cut and where, and the voice's
stamp. Written before the sound goes to the page, and closed when her
span of speaking ends. No row here is a line of the transcript: no note,
no letter and no model call reads this table, so nothing can cite it."""

from __future__ import annotations

import json
from dataclasses import dataclass

from openconsult.db import Database
from openconsult.patients.audit import Clock, now_local

TELLING, QUESTION = "telling", "question"
ENDED, STOPPED, FAILED, PAGE_GONE, BY_ITSELF, CONSULTATION_STOPPED = (
    "ended", "stopped", "failed", "page_gone", "by_itself", "consultation_stopped")
HOWS = (ENDED, STOPPED, FAILED, PAGE_GONE, BY_ITSELF, CONSULTATION_STOPPED)


@dataclass(frozen=True)
class Part:
    """One thing she says in a span: its kind, its words, where they came
    from, where it starts in the span's sound and how long it is."""
    kind: str
    words: str
    pass_n: int | None
    place: int | None
    offset_s: float
    sound_s: float


class Said:
    def __init__(self, db: Database, clock: Clock = now_local):
        self._db = db
        self._clock = clock

    def add_span(self, consultation_id: int, span: int, parts: list[Part], began_s: float, tail_s: float,
                 voice: dict) -> list[int]:
        """The rows of one span, in one transaction, numbered on from the
        consultation's last; their numbers."""
        made = self._clock().isoformat(timespec="seconds")
        with self._db.transaction() as con:
            last = con.execute("SELECT COALESCE(MAX(n), 0) FROM alba_said WHERE consultation_id = ?",
                               (consultation_id,)).fetchone()[0]
            numbers = []
            for i, part in enumerate(parts, 1):
                con.execute(
                    "INSERT INTO alba_said (consultation_id, n, span, kind, words, pass_n, place, offset_s, sound_s, began_s, "
                    "tail_s, voice, made_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (consultation_id, last + i, span, part.kind, part.words, part.pass_n, part.place, round(part.offset_s, 3),
                     round(part.sound_s, 3), round(began_s, 3), round(tail_s, 3), json.dumps(voice, sort_keys=True), made))
                numbers.append(last + i)
        return numbers

    def played(self, consultation_id: int, span: int, played_s: float) -> None:
        self._db.execute("UPDATE alba_said SET played_s = ? WHERE consultation_id = ? AND span = ? AND played_s IS NULL",
                         (round(played_s, 3), consultation_id, span))

    def end_span(self, consultation_id: int, span: int, how: str, ended_s: float, at_s: float | None,
                 failure: str | None = None) -> None:
        """How the span ended and when. at_s is how far into the span's
        sound the page had played when it was stopped or failed, or None
        when it is not known; each row's cut is that place inside its own
        sound, and the telling counts as told only when played past its end."""
        if how not in HOWS:
            raise ValueError(f"not a way to end: {how}")
        rows = self._db.query("SELECT id, kind, offset_s, sound_s FROM alba_said WHERE consultation_id = ? AND span = ?",
                              (consultation_id, span))
        with self._db.transaction() as con:
            for row in rows:
                cut, whole = _cut(how, at_s, row["offset_s"], row["sound_s"])
                told = None if row["kind"] != TELLING else int(whole)
                con.execute("UPDATE alba_said SET how = ?, ended_s = ?, cut_s = ?, told = ?, failure = ? WHERE id = ?",
                            (how, round(ended_s, 3), cut, told, failure, row["id"]))

    def silence_ended(self, consultation_id: int, span: int, silence_to_s: float) -> None:
        self._db.execute("UPDATE alba_said SET silence_to_s = ? WHERE consultation_id = ? AND span = ?",
                         (round(silence_to_s, 3), consultation_id, span))

    def of(self, consultation_id: int) -> list[dict]:
        rows = self._db.query("SELECT * FROM alba_said WHERE consultation_id = ? ORDER BY n", (consultation_id,))
        return [dict(row) for row in rows]


def _cut(how: str, at_s: float | None, offset_s: float, sound_s: float) -> tuple[float | None, bool]:
    """Where inside one part she was cut (None when not reached or not cut),
    and whether the part was played to its end."""
    if how == ENDED:
        return None, True
    if at_s is None or at_s <= offset_s:
        return None, False                       # not reached, or where she was is not known
    inside = at_s - offset_s
    if inside >= sound_s:
        return None, True
    return round(inside, 3), False
