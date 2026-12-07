"""The rows of the sound check (spec 15.15, ruling 6; V1_LESSONS 4.18):
each check with the names of the speaker and the microphone as the
browser gave them, what was measured and the doctor's answer. Nothing of
the sound is kept. A tap acts only when the newest check for the speaker
and the microphone in use passed (ruling 23): a failed check is kept with
its way of failing and takes the taps off until a later one passes."""

from __future__ import annotations

import json

from openconsult.db import Database
from openconsult.patients.audit import Clock, now_local

COLUMNS = ("speaker", "microphone", "heard", "level_db", "room_db", "delay_s", "tail_s", "answer", "passed", "failure")


class Checks:
    def __init__(self, db: Database, clock: Clock = now_local):
        self._db = db
        self._clock = clock

    def add(self, voice: dict | None = None, **found) -> int:
        values = {name: found.get(name) for name in COLUMNS}
        values["passed"] = int(bool(values["passed"]))
        names = ", ".join(("at", *COLUMNS, "voice"))
        marks = ", ".join("?" for _ in range(len(COLUMNS) + 2))
        cursor = self._db.execute(f"INSERT INTO alba_check ({names}) VALUES ({marks})",
                                  (self._clock().isoformat(timespec="seconds"), *values.values(),
                                   json.dumps(voice or {}, sort_keys=True)))
        return int(cursor.lastrowid)

    def get(self, check_id: int | None) -> dict | None:
        if check_id is None:
            return None
        found = self._db.query_one("SELECT * FROM alba_check WHERE id = ?", (check_id,))
        return dict(found) if found else None

    def last_passed(self) -> dict | None:
        """The last check that passed: the speaker and the microphone a tap acts under."""
        found = self._db.query_one("SELECT * FROM alba_check WHERE passed = 1 ORDER BY id DESC LIMIT 1")
        return dict(found) if found else None

    def last(self) -> dict | None:
        found = self._db.query_one("SELECT * FROM alba_check ORDER BY id DESC LIMIT 1")
        return dict(found) if found else None

    def newest(self) -> dict | None:
        """The newest check of all, passed or failed (ruling 23): it decides while the speaker and the microphone
        in use are not known yet, so a failed check takes the taps off until one passes."""
        return self.last()

    def newest_for(self, speaker: str, microphone: str, up_to: int | None = None) -> dict | None:
        """The newest check, passed or failed, for this speaker and this microphone, no newer than check up_to:
        where the app knows the two in use, this check decides (ruling 23; the review of run 11b's plan, point 5)."""
        sql, args = "SELECT * FROM alba_check WHERE speaker = ? AND microphone = ?", [speaker, microphone]
        if up_to is not None:
            sql, args = sql + " AND id <= ?", [*args, up_to]
        found = self._db.query_one(sql + " ORDER BY id DESC LIMIT 1", tuple(args))
        return dict(found) if found else None
