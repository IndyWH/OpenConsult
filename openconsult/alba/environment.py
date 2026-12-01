"""Where Alba's voice lives and how it is installed (spec 15.15, rulings 2
and 3; the details of run 11a; 15.8, ruling 34): Piper in an environment
of its own under the data folder, built by uv from the lock file beside
the worker; then the voice's two files, fetched once from the makers'
store at the pinned revision with no token, skipped when they are there
and match. openconsult install-voice runs it. The revision and the two
checksums stand together here, so another file is one small change."""

from __future__ import annotations

import hashlib
import os
import shutil
import subprocess
import urllib.request
from pathlib import Path
from typing import Callable, Mapping

from openconsult import words as app_words
from openconsult.alba import words
from openconsult.speech import environment as speech_environment

HERE = Path(__file__).resolve().parent
WORKER_FOLDER = HERE / "piper"
VOICE = "voice"
VOICE_NAME = "en_GB-alba-medium"
# The makers' store at its newest revision on 1 Dec 2026 (the owner's word of that day: the latest file).
STORE = "https://huggingface.co/rhasspy/piper-voices/resolve"
REVISION = "a2a2ad2739cb8a08e4fca97d6d08cd635d8333b7"
PATH_IN_STORE = "en/en_GB/alba/medium"
FILES = {
    f"{VOICE_NAME}.onnx": "1f9da809b6da1ef4190bb5dd6cce4f4af803274539e9cf9e0693085150bac3d7",
    f"{VOICE_NAME}.onnx.json": "ed4b1f015a8aae5eb26d4bdeed7b712c660f5698a0dd954aa6df9c8be60b900b",
}
# A plain GET with no account, no token and no header but this one.
USER_AGENT = "openconsult-install-voice/2.0"
FETCH_TIMEOUT_S = 120.0
CHUNK = 1 << 20


def folder(data_folder: Path) -> Path:
    return Path(data_folder) / VOICE


def venv(data_folder: Path) -> Path:
    return folder(data_folder) / ".venv"


def python(data_folder: Path, system: str | None = None) -> Path:
    return speech_environment.python_in(venv(data_folder), system)


def voice_folder(data_folder: Path) -> Path:
    return folder(data_folder) / VOICE_NAME


def model_path(data_folder: Path) -> Path:
    return voice_folder(data_folder) / f"{VOICE_NAME}.onnx"


def installed(data_folder: Path, system: str | None = None) -> bool:
    """A path check only: the environment's Python and the voice's two files."""
    return python(data_folder, system).exists() and all((voice_folder(data_folder) / name).is_file() for name in FILES)


def log_path(data_folder: Path) -> Path:
    where = folder(data_folder)
    where.mkdir(parents=True, exist_ok=True)
    return where / "worker.log"


def worker_command(data_folder: Path, system: str | None = None) -> list[str]:
    return [str(python(data_folder, system)), str(WORKER_FOLDER / "worker.py"), "--voice", str(model_path(data_folder)), "--revision", REVISION]


def worker_env(environ: Mapping[str, str] = os.environ) -> dict:
    """The speech workers' environment: no key, the hub's network off."""
    return speech_environment.worker_env(environ)


def url_of(name: str) -> str:
    return f"{STORE}/{REVISION}/{PATH_IN_STORE}/{name}"


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(CHUNK), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download(url: str, target: Path, opener: Callable = urllib.request.urlopen) -> int:
    """One GET into a part file, renamed when whole; the bytes written."""
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    part = target.with_name(target.name + ".part")
    size = 0
    with opener(request, timeout=FETCH_TIMEOUT_S) as answer, open(part, "wb") as fh:
        for chunk in iter(lambda: answer.read(CHUNK), b""):
            fh.write(chunk)
            size += len(chunk)
    part.replace(target)
    return size


def fetch_voice(data_folder: Path, opener: Callable = urllib.request.urlopen) -> dict:
    """Each file found when it matches its pin, else fetched once at the
    revision; a fetched file that does not match is deleted. The report:
    ok, fetched, bytes and the error."""
    where = voice_folder(data_folder)
    where.mkdir(parents=True, exist_ok=True)
    report = {"ok": False, "fetched": False, "bytes": 0, "error": None, "revision": REVISION}
    for name, pinned in FILES.items():
        target = where / name
        if target.is_file() and sha256_of(target) == pinned:
            report["bytes"] += target.stat().st_size
            continue
        try:
            report["bytes"] += download(url_of(name), target, opener)
        except OSError as exc:
            report["error"] = words.VOICE_FETCH_FAILED.format(reason=f"{type(exc).__name__}: {exc}"[:200])
            return report
        report["fetched"] = True
        if sha256_of(target) != pinned:
            target.unlink()
            report["error"] = words.VOICE_MISMATCH
            return report
    report["ok"] = True
    return report


def install(data_folder: Path, say: Callable = print, run: Callable = subprocess.run, which: Callable = shutil.which,
            environ: Mapping[str, str] = os.environ, opener: Callable = urllib.request.urlopen) -> int:
    """The environment from the lock file (uv audits and changes nothing
    when it is complete), then the voice's one fetch. Exit codes: 7 uv or
    the environment, 8 the fetch."""
    uv = which(speech_environment.UV)
    if uv is None:
        say(app_words.UV_MISSING)
        return 7
    target = venv(Path(data_folder))
    target.parent.mkdir(parents=True, exist_ok=True)
    say(words.VOICE_BUILDING.format(folder=target.parent))
    done = run([uv, "sync", "--locked", "--project", str(WORKER_FOLDER), "--python", speech_environment.PYTHON],
               env={**environ, "UV_PROJECT_ENVIRONMENT": str(target)}, capture_output=True, text=True)
    if done.returncode != 0:
        reason = speech_environment._last_line(done.stderr) or speech_environment._last_line(done.stdout)
        say(words.VOICE_BUILD_FAILED.format(reason=reason or f"uv exit code {done.returncode}"))
        return 7
    say(words.VOICE_FETCHING.format(revision=REVISION[:12], folder=voice_folder(data_folder)))
    report = fetch_voice(Path(data_folder), opener)
    if not report["ok"]:
        say(report["error"])
        return 8
    size = speech_environment.plain_size(report["bytes"])
    say((words.VOICE_FETCHED if report["fetched"] else words.VOICE_FOUND).format(size=size))
    say(words.VOICE_INSTALLED)
    return 0
