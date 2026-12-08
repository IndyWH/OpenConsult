"""The stand-in patient (spec 13.5; 15.15, rulings 8, 36, 39 and 40; the
details of run 11b): signs in once, waits for a live consultation, reads
its page's state as a reader, and answers the doctor and Alba out loud as
the patient of a case of the teaching bank, through the patient job of
stage 10 unchanged, in a saved voice of the cast. It speaks only in a
consultation marked as the stand-in's. It prints no patient's name and
records none, and its record holds no password and no cookie."""

from __future__ import annotations

import json
import threading
import time
from pathlib import Path
from typing import Callable

from openconsult.bench.standin import words
from openconsult.bench.standin.turns import Ears, Turn
from openconsult.teaching import frames

CAST = Path(__file__).resolve().parent / "cast.json"
OLDER_FROM = 60                 # draft: a scenario's age from which the patient is older (the details' draft rule)
RECORD = "standin-record.jsonl"
FIND_EVERY_S = 1.0
JOB = "teaching_patient"
OWN_TAIL_S = 0.3                # draft: the room just after its own sound is still its own, to the ear


def choose_voice(cast: list[dict], patient: dict) -> tuple[str | None, str]:
    """The details' draft rule: the first voice whose label fits the scenario's sex, and older or not
    where its age says so; then, said plainly, the first of that sex whose age is not labelled, then any of that sex."""
    sex = "F" if str(patient.get("sex", "")).lower().startswith("f") else "M"
    older = int(patient.get("age") or 0) >= OLDER_FROM
    plain = {"sex": "female" if sex == "F" else "male", "older": "older" if older else "not older"}
    same = [v for v in cast if v.get("sex") == sex]
    for pick, why in (([v for v in same if v.get("older") is older], words.VOICE_WHY_FITS),
                      ([v for v in same if v.get("older") is None], words.VOICE_WHY_SEX), (same, words.VOICE_WHY_ANY)):
        if pick:
            return pick[0]["name"], why.format(**plain)
    return None, words.VOICE_NONE.format(**plain)


class Record:
    """One line a thing it did, under the folder the line gives it, and nowhere else."""

    def __init__(self, folder: Path, clock: Callable[[], float] = time.time):
        self.path = Path(folder) / RECORD
        self.clock = clock
        self._lock = threading.Lock()

    def write(self, kind: str, **fields) -> None:
        with self._lock, open(self.path, "a", encoding="utf-8") as fh:
            fh.write(json.dumps({"kind": kind, "at": round(self.clock(), 3), **fields}, ensure_ascii=False) + "\n")


class Standin:
    """One consultation's run: the reader's loop, and the answer in a thread of its own so the reader keeps reading."""

    def __init__(self, door, voice, scenario: dict, record: Record, case: int, voice_name: str,
                 say: Callable = print, clock: Callable[[], float] = time.time, ears: Ears | None = None,
                 make_ear: Callable | None = None):
        self.door, self.voice, self.scenario, self.record = door, voice, scenario, record
        self.case, self.voice_name, self.say, self.clock = case, voice_name, say, clock
        self.ears = ears or Ears()
        self.make_ear = make_ear                  # the ear on the room (mail 16), opened in a marked consultation alone
        self.lock = threading.Lock()
        self.speaking = False
        self.answers = 0
        self.thread: threading.Thread | None = None     # the answer in hand, if any

    def follow(self, sock, first: dict, beat_s: float, beat: str, silent: bool = False) -> None:
        """Read until the consultation is no longer live: a beat, then the state the app sends back. Silent: in a
        consultation not marked as the stand-in's, nothing is heard and nothing answered."""
        from websockets.exceptions import ConnectionClosed
        state = first
        ear = None if silent else self.open_ear()
        try:
            while state.get("state") == "live":
                if not silent:
                    self.heard(state)
                try:
                    sock.send(beat)
                    message = json.loads(sock.recv(timeout=beat_s))
                except TimeoutError:
                    continue                          # the app sends a state only when it has changed
                except (ConnectionClosed, OSError, ValueError):
                    break
                if isinstance(message, dict) and message.get("type") == "state":
                    state = message["state"]
                    time.sleep(beat_s / 2)            # a steady beat, not a race, while the state changes fast
        finally:
            if ear is not None:
                ear.stop()
                self.ears.room = None
        self.say(words.ENDED.format(n=first.get("id")))
        self.record.write("ended", consultation=first.get("id"))

    def open_ear(self):
        """The ear, when one is given and the microphone opens; otherwise it says so and waits as before."""
        if self.make_ear is None:
            return None
        ear = self.make_ear(self.counts)
        if ear.start():
            self.ears.room = ear
            self.say(words.EAR_LISTENING)
            self.record.write("ear", listening=True)
            return ear
        self.say(words.EAR_UNOPENED.format(reason=ear.reason))
        self.record.write("ear", listening=False, reason=ear.reason)
        return None

    def counts(self, at: float) -> bool:
        """A voice the ear heard at that moment may be the doctor's: not while it speaks or just after its own sound,
        not while Alba speaks."""
        if self.speaking or self.ears.alba_quiet_since is None:
            return False
        last = self.ears.spoken[-1] if self.ears.spoken else None
        return last is None or last.ended is None or at > last.ended + OWN_TAIL_S

    def heard(self, state: dict) -> None:
        now = self.clock()
        with self.lock:
            before = set(self.ears.pending.lines) | set(self.ears.own)
            self.ears.hear(state, now)
            for n in sorted(set(self.ears.pending.lines) - before):
                self.say(words.HEARD_DOCTOR.format(n=n))
                self.record.write("heard", line=n, end_s=_end_of(state, n), offset=self.ears.offset)
            for n in sorted(set(self.ears.own) - before):
                self.record.write("own_line", line=n)
            turn = self.ears.due(now, self.speaking)
            if turn is None:
                return
            self.speaking = True
        if turn.alba:
            self.say(words.HEARD_ALBA)
        self.thread = threading.Thread(target=self.answer, args=(turn,), daemon=True)
        self.thread.start()

    def answer(self, turn: Turn) -> None:
        try:
            self._answer(turn)
        finally:
            with self.lock:
                self.speaking = False

    def _answer(self, turn: Turn) -> None:
        self.say(words.ANSWERING)
        with self.lock:
            conversation = list(self.ears.conversation)
        call_started = self.clock()
        result = self.door.ask(JOB, frames.patient_message(self.scenario, conversation, turn.doctor()))
        call_returned = self.clock()
        answer = result.answer if result.ok and isinstance(result.answer, dict) else None
        reply = (answer or {}).get("reply") or ""
        common = {"lines": turn.lines, "alba": turn.alba, "doctor_final_at": turn.last_final_at,
                  "call_started": call_started, "call_returned": call_returned, "case": self.case, "voice": self.voice_name}
        if not reply.strip():
            reason = result.failure or "empty reply"
            self.say(words.NO_REPLY.format(reason=reason))
            self.record.write("failed", reason=reason, detail=(result.detail or "")[:200], **common)
            with self.lock:
                self.ears.answered(turn, None)
            return
        with self.lock:
            spoken = self.ears.spoke(reply, call_returned)
        times = self.voice.speak(reply, self.clock)
        with self.lock:
            spoken.began = times.get("first_sound_at") or call_returned
            spoken.ended = times.get("sound_end_at") or self.clock()
            self.ears.answered(turn, reply)
            self.answers += 1
        self.say(words.SPOKE.format(seconds=f"{spoken.ended - spoken.began:.1f}"))
        self.record.write("answer", n=self.answers, reply=reply, facts_used=answer.get("facts_used"),
                          first_sound_at=times.get("first_sound_at"), sound_end_at=times.get("sound_end_at"),
                          first_s=times.get("first_s"), make_s=times.get("make_s"), sound_error=times.get("error"),
                          call_ms=result.wall_ms, **common)


def _end_of(state: dict, n: int):
    for line in (state.get("transcript") or {}).get("lines") or []:
        if line.get("n") == n:
            return line.get("end")
    return None


def find(app, say: Callable, record: Record, sleep: Callable = time.sleep, stop: Callable[[], bool] = lambda: False):
    """The first consultation after the newest on the pages that the app accepts and that is live: its socket and state."""
    say(words.WAITING)
    newest = app.newest()
    while not stop():
        for n in range(max(newest, 1), newest + 1 + _look_ahead()):
            opened = app.socket(n)
            if opened is None:
                continue
            sock, first = opened
            if first.get("state") == "live":
                record.write("consultation", consultation=n, standin=bool(first.get("standin")))
                return n, sock, first
            sock.close()
        sleep(FIND_EVERY_S)
    return None


def _look_ahead() -> int:
    from openconsult.bench.standin.session import LOOK_AHEAD
    return LOOK_AHEAD
