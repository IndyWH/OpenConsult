"""The stand-in's voice (the details of run 11b): the Pocket TTS worker in
its own environment, one saved voice of the cast given as a path, and the
system's own player, pw-play, at the default speaker with the volume
untouched. pw-play is PipeWire's: the stand-in speaks only on Linux with
PipeWire, and says so plainly where it is absent."""

from __future__ import annotations

import os
import shutil
import subprocess
import time
from pathlib import Path
from typing import Callable, Mapping

from openconsult.bench.standin import install
from openconsult.speech import environment as speech_environment
from openconsult.speech.worker import Worker, WorkerGone

PLAYER = "pw-play"
READY_S = 180.0           # the weights load from a cold disk in well under a minute
PIECE_S = 30.0            # one piece of sound: far less, unless the worker has stopped
TOKEN_NAMES = ("HF_TOKEN", "HUGGING_FACE_HUB_TOKEN", "HF_TOKEN_PATH")


def worker_env(folder: Path, environ: Mapping[str, str] = os.environ) -> dict:
    """The helper environment with the telemetry switch, the hub's network off, every cache inside the
    program's folder, no card and no token."""
    env = {k: v for k, v in speech_environment.helper_env(environ).items() if k not in TOKEN_NAMES}
    folder = Path(folder)
    env.update({"HF_HOME": str(folder / "hf"), "HF_HUB_OFFLINE": "1", "HF_HUB_DISABLE_TELEMETRY": "1",
                "HF_HUB_DISABLE_UPDATE_CHECK": "1", "HF_HUB_DISABLE_XET": "1", "DO_NOT_TRACK": "1",
                "XDG_CACHE_HOME": str(folder / "cache"), "XDG_CONFIG_HOME": str(folder / "config"),
                "TORCH_HOME": str(folder / "cache" / "torch"), "CUDA_VISIBLE_DEVICES": "",
                "PYTHON_KEYRING_BACKEND": "keyring.backends.null.Keyring"})
    return env


def worker_command(folder: Path, voice: Path) -> list[str]:
    return [str(install.python(folder)), str(install.PROJECT / "worker.py"), "--weights", str(install.weights(folder)),
            "--voice", str(voice)]


def player_command(rate: int, which: Callable = shutil.which) -> list[str] | None:
    # --raw: the sound comes with no header; without it pw-play looks for a file's header in it and ends at once.
    found = which(PLAYER)
    return None if found is None else [found, "--raw", "--rate", str(rate), "--channels", "1", "--format", "s16", "-"]


TRY_S = 0.1        # the moment of silence the player is given at the start
TRY_WAIT_S = 3.0   # a player that takes it ends in well under this


def try_player(command: list[str], popen: Callable = subprocess.Popen, rate: int = 24000) -> bool:
    """Once, at the start: a moment of silence into the player. False when it does not take it (it ends with an error,
    or its input is closed under it). A player still running after the wait has taken it (one linked to no speaker
    never ends); it is stopped."""
    try:
        player = popen(command, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except OSError:
        return False
    try:
        player.stdin.write(bytes(2 * int(rate * TRY_S)))
        player.stdin.close()
    except OSError:
        player.kill()
        player.wait()
        return False
    try:
        return player.wait(timeout=TRY_WAIT_S) == 0
    except subprocess.TimeoutExpired:
        player.kill()
        player.wait()
        return True


class Voice:
    """One worker for the run; speak() streams a reply into the player and returns its times."""

    def __init__(self, folder: Path, voice: Path, environ: Mapping[str, str] = os.environ,
                 popen: Callable = subprocess.Popen, which: Callable = shutil.which):
        self.worker = Worker(worker_command(folder, voice), log_path=Path(folder) / "worker.log",
                             env=worker_env(folder, environ), ready_timeout_s=READY_S, request_timeout_s=PIECE_S)
        self._popen, self._which = popen, which
        self.player = None

    def start(self) -> dict | None:
        """The worker's ready frame, or None with its reason in the worker's state."""
        self.worker.start()
        return self.worker.info if self.worker.wait_ready() else None

    def speak(self, text: str, clock: Callable[[], float] = time.time) -> dict:
        """The reply into pw-play piece by piece: first_sound_at is when the first piece went to the player."""
        rate = int(self.worker.info.get("rate") or 24000)
        command = player_command(rate, self._which)
        times = {"asked_at": clock(), "first_sound_at": None, "sound_end_at": None, "samples": 0, "error": None}
        if command is None:
            times["error"] = "no player"
            return times
        self.player = self._popen(command, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            self.worker.request({"type": "speak", "text": text})
            while True:
                header, pcm = self.worker.request_with_payload({"type": "next"})
                if header.get("type") != "piece":
                    times.update({k: header.get(k) for k in ("make_s", "first_s")})
                    times["error"] = header.get("error")
                    break
                if times["first_sound_at"] is None:
                    times["first_sound_at"] = clock()
                times["samples"] += len(pcm) // 2
                self.player.stdin.write(pcm)
                self.player.stdin.flush()
        except (WorkerGone, OSError) as exc:
            times["error"] = f"{type(exc).__name__}: {exc}"[:200]
        finally:
            try:
                self.player.stdin.close()
            except OSError:
                pass
            self.player.wait()
            self.player = None
            times["sound_end_at"] = clock()
        return times

    def hush(self) -> None:
        """Ctrl+C: the player is killed at once."""
        if self.player is not None:
            self.player.kill()

    def close(self) -> None:
        self.hush()
        self.worker.stop()
