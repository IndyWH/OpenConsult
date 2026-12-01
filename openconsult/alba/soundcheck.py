"""The sound check (spec 15.15, rulings 6 and 13; V1_LESSONS 1.8, 4.18 and
section 12; the details of run 11a, The sound check). The page records the
microphone as the live page does, the app hands it the owner's sentence,
the page plays it and says when it began and ended, and the app measures
three things from the microphone's samples: whether it heard her at all,
how late her sound arrived, and how long it hung after the playing ended.
Then the doctor says whether they heard her clearly, and that answer
rules: a No fails the check whatever was measured. The result is kept
with the names of the speaker and the microphone; nothing of the sound is
kept. One check is one object, fed from one socket; the measuring is a
function of samples alone, run by tests."""

from __future__ import annotations

import math
import threading
from array import array
from dataclasses import dataclass

from openconsult.alba import words
from openconsult.alba.silence import TAIL_CEILING_S
from openconsult.speech.loudness import dbfs, rms_of

# Drafts of run 11a (the plan, item 8; item 14, point 9), each for the owner's word.
ROOM_S = 0.5            # the room's level: the microphone's last half second before her sound is handed over
HEARD_DB = 6.0          # heard: her stretch at least this much louder than the room
DELAY_MAX_S = 1.0       # her sound is looked for at most this late
FRAME_S = 0.01          # the step of the match of her sound in the microphone's
TAIL_WINDOW_S = 0.1     # the tail ends at the first window of this length ...
TAIL_WITHIN_DB = 3.0    # ... whose level is back within this much of the room's
LISTEN_AFTER_S = TAIL_CEILING_S + 0.5    # the microphone is heard this long after the page's ended
ROOM_FLOOR_DB = -90.0   # a microphone of pure zeros has a room of this level, not of minus infinity

# The kinds of failing, as the table keeps them (version 15); each has its sentence.
MIC_REFUSED, PLAY_FAILED, NOT_CLEAR, NOT_HEARD, TAIL_LONG = "mic_refused", "play_failed", "no", "not_heard", "tail_over"


@dataclass(frozen=True)
class Measured:
    room_db: float
    level_db: float
    heard: bool
    delay_s: float
    tail_s: float


def _envelope(samples, rate: int) -> list[float]:
    """The RMS of each frame of FRAME_S."""
    step = max(1, round(FRAME_S * rate))
    return [rms_of(samples[k:k + step]) for k in range(0, len(samples) - step + 1, step)]


def _level(samples) -> float:
    return max(ROOM_FLOOR_DB, dbfs(rms_of(samples))) if len(samples) else ROOM_FLOOR_DB


def best_delay(her, her_rate: int, heard, rate: int) -> float:
    """The lag, 0 to DELAY_MAX_S, at which her sound's envelope best
    matches the microphone's from the hand-over (mean taken away)."""
    mine, theirs = _envelope(her, her_rate), _envelope(heard, rate)
    if not mine or not theirs:
        return 0.0
    mean = sum(mine) / len(mine)
    mine = [m - mean for m in mine]
    best, best_lag = -math.inf, 0
    for lag in range(0, round(DELAY_MAX_S / FRAME_S) + 1):
        window = theirs[lag:lag + len(mine)]
        if len(window) < len(mine) // 2:
            break
        there = sum(window) / len(window)
        score = sum(a * (b - there) for a, b in zip(mine, window))
        if score > best:
            best, best_lag = score, lag
    return round(best_lag * FRAME_S, 3)


def measure(mic, rate: int, handed: int, ended: int, her, her_rate: int) -> Measured:
    """mic: every sample the microphone gave; handed and ended: the
    samples received when her sound was handed over and when the page said
    it ended; her: the sound she was given."""
    room = _level(mic[max(0, handed - round(ROOM_S * rate)):handed])
    delay = best_delay(her, her_rate, mic[handed:], rate)
    start = handed + round(delay * rate)
    level = _level(mic[start:start + round(len(her) / her_rate * rate)])
    window = round(TAIL_WINDOW_S * rate)
    tail = None
    for at in range(ended, len(mic) - window + 1, window):
        if _level(mic[at:at + window]) <= room + TAIL_WITHIN_DB:
            tail = (at - ended) / rate
            break
    if tail is None:
        tail = max(0, len(mic) - ended) / rate       # never back to the room's level while it was heard
    return Measured(round(room, 1), round(level, 1), level >= room + HEARD_DB, delay, round(tail, 2))


def verdict(measured: Measured | None, answer: str | None, page_failure: tuple[str, str] | None) -> tuple[bool, str | None, str | None]:
    """passed, the kind of failing, and its sentence. A page that could not
    open the microphone or play her has nothing to measure; else a No
    rules; then what was heard."""
    if page_failure is not None:
        kind, reason = page_failure
        return False, kind, (words.CHECK_MIC_REFUSED if kind == MIC_REFUSED else words.CHECK_PLAY_FAILED).format(reason=reason)
    if answer != "yes":
        return False, NOT_CLEAR, words.CHECK_NOT_CLEAR
    if measured is None or not measured.heard:
        return False, NOT_HEARD, words.CHECK_NOT_HEARD
    if measured.tail_s > TAIL_CEILING_S:
        return False, TAIL_LONG, words.CHECK_TAIL_LONG.format(tail=f"{measured.tail_s:.1f}", ceiling=f"{TAIL_CEILING_S:.1f}")
    return True, None, words.CHECK_PASSED


class SoundCheck:
    """One sound check, as its socket feeds it. hand() is due once the room
    has been heard for ROOM_S; the result is due when the page has said
    how the playing went, the microphone has been heard LISTEN_AFTER_S
    beyond its end, and the doctor has answered."""

    def __init__(self, voice, checks, speaker: str | None = None, microphone: str | None = None):
        self.voice, self.checks = voice, checks
        self.speaker, self.microphone = speaker, microphone
        self.rate: int | None = None
        self.mic = array("h")
        self.her: array | None = None
        self.her_rate = 0
        self.handed: int | None = None
        self.ended: int | None = None
        self.page_failure: tuple[str, str] | None = None
        self.answer: str | None = None
        self.measured: Measured | None = None
        self.result: dict | None = None
        self.lock = threading.Lock()

    def begin(self, rate: int) -> None:
        self.rate = rate

    def devices(self, speaker, microphone) -> None:
        self.speaker, self.microphone = str(speaker or words.NOT_TOLD), str(microphone or words.NOT_TOLD)

    def piece(self, pcm: bytes) -> bool:
        """Keep the piece; True when her sound is due to be handed over."""
        with self.lock:
            if self.rate is None or self.result is not None:
                return False
            self.mic.frombytes(pcm[:len(pcm) - len(pcm) % 2])
            if self.ended is not None and self.measured is None and len(self.mic) - self.ended >= LISTEN_AFTER_S * self.rate:
                self.measured = measure(self.mic, self.rate, self.handed, self.ended, self.her, self.her_rate)
            return self.handed is None and len(self.mic) >= ROOM_S * self.rate

    def hand(self):
        """Her sentence made, and the sample it is handed over at; a
        failure of the voice ends the check with its reason."""
        with self.lock:
            if self.handed is not None:
                return None
            self.handed = len(self.mic)
        sound = self.voice.speak(words.SOUND_CHECK)
        if not sound.ok:
            with self.lock:
                self.page_failure = (PLAY_FAILED, sound.error)
            return sound
        self.her, self.her_rate = array("h", sound.pcm), sound.rate
        return sound

    def page_said(self, event: str, reason: str | None = None) -> None:
        with self.lock:
            if self.ended is not None or self.page_failure is not None:
                return
            if event == "mic_refused" and self.handed is None:
                self.page_failure = (MIC_REFUSED, str(reason or event))
            elif self.handed is None:
                return
            elif event == "ended":
                self.ended = len(self.mic)
            elif event in ("failed", "stopped"):
                self.page_failure = (PLAY_FAILED, str(reason or event))

    def answered(self, answer: str) -> None:
        if answer in ("yes", "no") and self.answer is None:
            self.answer = answer

    def finish(self) -> dict | None:
        """The result, once, when it is due: written as a row of alba_check."""
        with self.lock:
            if self.result is not None:
                return None
            due = self.page_failure is not None or (self.measured is not None and self.answer is not None)
            if not due:
                return None
            passed, failure, sentence = verdict(self.measured, self.answer, self.page_failure)
            m = self.measured
            row = self.checks.add(voice=getattr(self.voice, "stamp", {}), speaker=self.speaker or words.NOT_TOLD,
                                  microphone=self.microphone or words.NOT_TOLD,
                                  heard=None if m is None else int(m.heard), level_db=None if m is None else m.level_db,
                                  room_db=None if m is None else m.room_db, delay_s=None if m is None else m.delay_s,
                                  tail_s=None if m is None else m.tail_s, answer=self.answer, passed=passed, failure=failure)
            self.result = {"type": "result", "passed": passed, "sentence": sentence, "check": row}
            return self.result

    @property
    def awaiting_answer(self) -> bool:
        return self.ended is not None and self.answer is None and self.page_failure is None
