"""The stand-in's ear on the room (run 11b, mail 16): the default microphone
read as a level meter and nothing more, while a consultation marked as the
stand-in's is live. No speech model, nothing recorded, nothing written:
each tenth of a second of sound is read from the recorder's pipe, its level
taken, and dropped. It keeps the level of the moment and when a voice that
was not its own was last heard, nothing else. Where the microphone cannot
be opened, the stand-in waits as it did before the ear."""

from __future__ import annotations

import math
import subprocess
import threading
import time
from array import array
from typing import Callable

RATE = 16000
WINDOW_S = 0.1
SPEECH_DB = -34.0         # draft: a level above this is a voice in the room (the room near -39 dB in the trials)
FIRST_S = 2.0             # draft: the wait for the first tenth of a second before the microphone is called unopened
RECORDER = ("pw-record", "--rate", str(RATE), "--channels", "1", "--format", "s16", "-")


def recorder_command() -> list[str]:
    """The default microphone, raw, to the pipe: no file. The suite's guard replaces this."""
    return list(RECORDER)


def level_of(block: bytes) -> float:
    """The level of a block of 16-bit samples in dB below full scale; silence is minus infinity."""
    samples = array("h")
    samples.frombytes(block[: len(block) - len(block) % 2])
    if not samples:
        return float("-inf")
    rms = math.sqrt(sum(s * s for s in samples) / len(samples))
    return 20 * math.log10(rms / 32768) if rms else float("-inf")


class Ear:
    """Reads the room's level in a thread of its own. counts(at) says whether a voice heard at that moment may be the
    doctor's: not while the stand-in speaks or just after, not while Alba speaks."""

    def __init__(self, counts: Callable[[float], bool], clock: Callable[[], float] = time.time,
                 command: Callable[[], list[str]] | None = None, popen: Callable = subprocess.Popen):
        self.counts, self.clock = counts, clock
        self.command, self.popen = command or recorder_command, popen
        self.level_db: float | None = None
        self.last_voice_at: float | None = None
        self.listening = False
        self.reason: str | None = None
        self._process = None
        self._first = threading.Event()
        self._thread: threading.Thread | None = None

    def start(self) -> bool:
        """True once the first tenth of a second has come; otherwise False, with the reason, and nothing left running."""
        try:
            self._process = self.popen(self.command(), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                       stderr=subprocess.DEVNULL)
        except OSError as error:
            self.reason = str(error.strerror or error)
            return False
        self._thread = threading.Thread(target=self._read, daemon=True)
        self._thread.start()
        if not self._first.wait(FIRST_S):
            self.reason = f"no sound came from it in {FIRST_S:g} s"
            self.stop()
            return False
        self.listening = True
        return True

    def _read(self) -> None:
        size = int(RATE * WINDOW_S) * 2
        stream = self._process.stdout
        while True:
            block = stream.read(size)
            if not block:
                break
            at = self.clock()
            self.level_db = level_of(block)
            del block                                  # the sound itself is never kept
            self._first.set()
            if self.level_db > SPEECH_DB and self.counts(at):
                self.last_voice_at = at
        self.listening = False

    def stop(self) -> None:
        self.listening = False
        process, self._process = self._process, None
        if process is not None and process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=2)
            except subprocess.TimeoutExpired:
                process.kill()
