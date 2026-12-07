"""Where the stand-in's voice program lives and how it is installed (spec
15.15, ruling 36; the details of run 11b), the pattern of Alba's voice: Pocket
TTS in an environment of its own, built by uv from the lock file beside the
worker, in a folder the bench is given (never the repo, never an app's data
folder); then the two open files of the voice without voice cloning,
fetched once at their pinned revisions with no token, skipped when they are
there and match. The gated weights are never fetched, read or asked for:
the worker loads these two files by their paths alone."""

from __future__ import annotations

import hashlib
import os
import shutil
import subprocess
import urllib.request
from pathlib import Path
from typing import Callable, Mapping

from openconsult import words as app_words
from openconsult.bench.standin import words
from openconsult.settings import paths
from openconsult.speech import environment as speech_environment

HERE = Path(__file__).resolve().parent
PROJECT = HERE / "pocket"
REPO = HERE.parents[2]
STORE = "https://huggingface.co/kyutai/pocket-tts-without-voice-cloning/resolve"
# name: (revision, path in the store, sha256, bytes). The revisions the wheel 4.0.1's English config names.
FILES = {
    "model.safetensors": ("a7056f505a4a8ca72d8b5fb1440071d6f1a35739", "languages/english/model.safetensors",
                          "4c56cbd171c63e8a26ea61f5d48b8a0cd8f3c51f4652c0ab9a19bfcced8c931d", 219_029_196),
    "tokenizer.json": ("00eac05ed3d16bdc3f6b5d598874019c34a89214", "languages/english/tokenizer.json",
                       "f498428e1eafee50492f7be13dc9bfafcfc12e508cd0eb1b01c92ecd5d8c6687", 245_020),
}
DATABASE = "openconsult.db"
# A plain GET with no account, no token and no header but this one.
USER_AGENT = "openconsult-bench-standin-install/2.0"
FETCH_TIMEOUT_S = 120.0
CHUNK = 1 << 20


def venv(folder: Path) -> Path:
    return Path(folder) / ".venv"


def python(folder: Path, system: str | None = None) -> Path:
    return speech_environment.python_in(venv(folder), system)


def weights(folder: Path) -> Path:
    return Path(folder) / "weights"


def installed(folder: Path, system: str | None = None) -> bool:
    """A path check only: the environment's Python and the two files."""
    return python(folder, system).exists() and all((weights(folder) / name).is_file() for name in FILES)


def refused(folder: Path) -> str | None:
    """The place a folder may not be in: the repo, the app's data folder, or any folder holding an app's database."""
    folder = Path(folder).resolve()
    for place in (REPO, paths.default_data_folder()):
        place = Path(place).resolve()
        if folder == place or folder.is_relative_to(place):
            return str(place)
    for place in (folder, *folder.parents):
        if (place / DATABASE).exists():
            return str(place)
    return None


def url_of(name: str) -> str:
    revision, path, _, _ = FILES[name]
    return f"{STORE}/{revision}/{path}"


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


def fetch_weights(folder: Path, opener: Callable = urllib.request.urlopen) -> dict:
    """Each file found when it matches its pin, else fetched once at its
    revision; a fetched file that does not match is deleted."""
    where = weights(folder)
    where.mkdir(parents=True, exist_ok=True)
    report = {"ok": False, "fetched": False, "bytes": 0, "error": None}
    for name, (_, _, pinned, _) in FILES.items():
        target = where / name
        if target.is_file() and sha256_of(target) == pinned:
            report["bytes"] += target.stat().st_size
            continue
        try:
            report["bytes"] += download(url_of(name), target, opener)
        except OSError as exc:
            report["error"] = words.FETCH_FAILED.format(reason=f"{type(exc).__name__}: {exc}"[:200])
            return report
        report["fetched"] = True
        if sha256_of(target) != pinned:
            target.unlink()
            report["error"] = words.MISMATCH
            return report
    report["ok"] = True
    return report


def install(folder: Path, say: Callable = print, run: Callable = subprocess.run, which: Callable = shutil.which,
            environ: Mapping[str, str] = os.environ, opener: Callable = urllib.request.urlopen) -> int:
    """The environment from the lock file, then the weights' one fetch.
    Exit codes: 2 the folder refused, 7 uv or the environment, 8 the fetch."""
    place = refused(folder)
    if place is not None:
        say(words.FOLDER_REFUSED.format(place=place))
        return 2
    uv = which(speech_environment.UV)
    if uv is None:
        say(app_words.UV_MISSING)
        return 7
    target = venv(Path(folder))
    target.parent.mkdir(parents=True, exist_ok=True)
    say(words.BUILDING.format(folder=target))
    done = run([uv, "sync", "--locked", "--project", str(PROJECT), "--python", speech_environment.PYTHON],
               env={**environ, "UV_PROJECT_ENVIRONMENT": str(target)}, capture_output=True, text=True)
    if done.returncode != 0:
        reason = speech_environment._last_line(done.stderr) or speech_environment._last_line(done.stdout)
        say(words.BUILD_FAILED.format(reason=reason or f"uv exit code {done.returncode}"))
        return 7
    say(words.FETCHING.format(revision=FILES["model.safetensors"][0][:8], folder=weights(folder)))
    report = fetch_weights(Path(folder), opener)
    if not report["ok"]:
        say(report["error"])
        return 8
    size = speech_environment.plain_size(report["bytes"])
    say(words.FETCHED.format(size=size) if report["fetched"] else words.FOUND)
    say(words.INSTALLED)
    return 0
