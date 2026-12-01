"""The app's door to Alba's voice (spec 15.15, rulings 2 and 3; 6.2; 10.4;
R30): one joint the consultation and the sound check speak to, behind
which stands the Piper worker in its own environment, or nothing when it
is not installed. A call gives sound or a failure with its reason; it
never raises into a consultation, and a worker that has died is not
started again by itself: the next start of the app or of the voice does."""

from __future__ import annotations

import os
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Mapping

from openconsult.alba import environment, words
from openconsult.speech.worker import Worker, WorkerGone

NOT_INSTALLED, STOPPED, STARTING, READY, FAILED = "not_installed", "stopped", "starting", "ready", "failed"
# Loading the voice took about a second in v1; a cold disk after a reboot is slower.
WORKER_READY_S = 60.0
# R30: a sentence is made in well under a second on the processor; ten seconds is the limit of one call.
WORKER_REQUEST_S = 10.0


@dataclass(frozen=True)
class Sound:
    """What one call gave: 16-bit samples of one channel at rate, or a failure with its reason."""
    ok: bool
    pcm: bytes = b""
    rate: int = 0
    make_s: float = 0.0
    error: str | None = None

    @property
    def seconds(self) -> float:
        return len(self.pcm) / 2 / self.rate if self.rate else 0.0


class NotInstalled:
    """The door with no worker behind it: every call is a failure that says so."""

    installed = False
    state = NOT_INSTALLED
    reason = None
    stamp: dict = {}

    def start(self) -> None:
        pass

    def ready(self) -> str | None:
        return words.VOICE_NOT_INSTALLED

    def speak(self, text: str) -> Sound:
        return Sound(False, error=words.VOICE_NOT_INSTALLED)

    def close(self) -> None:
        pass


class WorkerVoice:
    """The Piper worker behind the door: started when the voice is switched
    on, left to load; the first use waits for it; a death is a failure with
    its reason (10.4)."""

    installed = True

    def __init__(self, data_folder: Path, environ: Mapping[str, str] = os.environ, command: list[str] | None = None,
                 clock: Callable = time.perf_counter, popen: Callable | None = None):
        self.data_folder = Path(data_folder)
        extra = {"popen": popen} if popen else {}
        self._worker = Worker(command or environment.worker_command(self.data_folder),
                              log_path=environment.log_path(self.data_folder), env=environment.worker_env(environ),
                              ready_timeout_s=WORKER_READY_S, request_timeout_s=WORKER_REQUEST_S, **extra)
        self._clock = clock

    def start(self) -> None:
        self._worker.start()

    def ready(self) -> str | None:
        """Wait once for the load; None when ready, else the reason."""
        if self._worker.state == "ready":
            return None
        if self._worker.state == "starting" and self._worker.wait_ready():
            return None
        if self._worker.state == "stopped":
            return words.VOICE_OFF
        return self._worker.reason or words.VOICE_NOT_READY

    @property
    def state(self) -> str:
        return self._worker.state

    @property
    def reason(self) -> str | None:
        return self._worker.reason

    @property
    def stamp(self) -> dict:
        """What made her sound: Piper's version, the file's sha256, the store's revision."""
        info = self._worker.info
        return {key: info.get(key) for key in ("piper", "sha256", "revision")} if info else {}

    def speak(self, text: str) -> Sound:
        started = self._clock()
        try:
            reply, payload = self._worker.request_with_payload({"type": "speak", "text": text})
        except WorkerGone as gone:
            return Sound(False, make_s=self._clock() - started, error=words.VOICE_STOPPED.format(reason=gone.detail))
        made = self._clock() - started
        if reply.get("type") != "sound" or not payload:
            return Sound(False, make_s=made, error=words.VOICE_STOPPED.format(
                reason=reply.get("message") or f"an answer of type {reply.get('type')!r}"))
        return Sound(True, payload, int(reply["rate"]), made)

    def close(self) -> None:
        self._worker.stop()


def make_voice(data_folder: Path, environ: Mapping[str, str] = os.environ, start: bool = True):
    """The app's voice for a data folder: the worker (started when asked)
    when the voice is installed there, else the door with nothing behind it."""
    if not environment.installed(Path(data_folder)):
        return NotInstalled()
    voice = WorkerVoice(Path(data_folder), environ)
    if start:
        voice.start()
    return voice


def silence(seconds: float, rate: int) -> bytes:
    return bytes(2 * round(seconds * rate))

