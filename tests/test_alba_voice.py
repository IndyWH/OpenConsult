"""Alba's voice as a program of its own (spec 15.15, rulings 2 and 3; 15.8,
ruling 34; 10.4; R30; rule 9 of run 11a): install-voice builds Piper's
environment from its lock and fetches the voice once, with no token, at
the pinned revision, skipped when the files match and deleted when they do
not; the app's door gives sound or a failure and never raises; the app's
own project gains no package. Made uv, made answers, a made worker: no
voice, no network."""

import hashlib
import io
import re
import sys
import textwrap
import tomllib
from pathlib import Path

from openconsult import words as app_words
from openconsult.alba import environment, voice, words
from openconsult.cli import main
from openconsult.speech.environment import KEY_NAMES

REPO = Path(__file__).resolve().parents[1]
FRAMES = REPO / "openconsult" / "speech" / "common"


class Done:
    def __init__(self, code, out="", err=""):
        self.returncode, self.stdout, self.stderr = code, out, err


class Answer(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()


def made_store(monkeypatch, files):
    """The pins set to the made bytes; an opener that answers each pinned URL and records each request."""
    pins = {name: hashlib.sha256(body).hexdigest() for name, body in files.items()}
    monkeypatch.setattr(environment, "FILES", pins)
    asked = []

    def opener(request, timeout=None):
        asked.append(request)
        name = request.full_url.rsplit("/", 1)[1]
        return Answer(files[name])
    return asked, opener


def uv_run(calls):
    def run(command, env=None, **kwargs):
        calls.append((command, env))
        return Done(0, err="Installed 7 packages")
    return run


def test_ruling_3_install_voice_builds_from_the_lock_and_fetches_at_the_pinned_revision_with_no_token(tmp_path, monkeypatch):
    data = tmp_path / "data"
    asked, opener = made_store(monkeypatch, {"en_GB-alba-medium.onnx": b"made voice", "en_GB-alba-medium.onnx.json": b"{}"})
    calls, said = [], []
    assert environment.install(data, say=said.append, run=uv_run(calls), which=lambda name: "/made-up/uv", environ={"PATH": "x"},
                               opener=opener) == 0
    command, env = calls[0]
    assert command[1:5] == ["sync", "--locked", "--project", str(environment.WORKER_FOLDER)]
    assert env["UV_PROJECT_ENVIRONMENT"] == str(environment.venv(data))
    assert [r.full_url for r in asked] == [f"https://huggingface.co/rhasspy/piper-voices/resolve/{environment.REVISION}/en/en_GB/alba/medium/{n}"
                                           for n in ("en_GB-alba-medium.onnx", "en_GB-alba-medium.onnx.json")]
    for request in asked:          # no token, no account: one header, the agent's name
        assert [(k.lower(), v) for k, v in request.header_items()] == [("user-agent", environment.USER_AGENT)] and request.data is None
    assert (environment.voice_folder(data) / "en_GB-alba-medium.onnx").read_bytes() == b"made voice"
    assert said[-2] == words.VOICE_FETCHED.format(size="1 kB") and said[-1] == words.VOICE_INSTALLED
    # Run again: the files are there and match, so nothing is fetched.
    asked.clear()
    said = []
    assert environment.install(data, say=said.append, run=uv_run([]), which=lambda name: "/made-up/uv", environ={}, opener=opener) == 0
    assert asked == [] and said[-2] == words.VOICE_FOUND
    # The command line reaches the same code.
    said = []
    assert main(["install-voice", "--data-folder", str(data)], say=said.append, run_process=uv_run([]), which=lambda name: "/made-up/uv",
                open_url=opener) == 0
    assert said[-1] == words.VOICE_INSTALLED and asked == []


def test_ruling_3_a_fetched_file_that_does_not_match_its_pin_is_deleted_and_the_command_fails(tmp_path, monkeypatch):
    data = tmp_path / "data"
    asked, opener = made_store(monkeypatch, {"en_GB-alba-medium.onnx": b"made voice", "en_GB-alba-medium.onnx.json": b"{}"})
    monkeypatch.setitem(environment.FILES, "en_GB-alba-medium.onnx", "0" * 64)
    said = []
    assert environment.install(data, say=said.append, run=uv_run([]), which=lambda name: "/made-up/uv", environ={}, opener=opener) == 8
    assert said[-1] == words.VOICE_MISMATCH and not (environment.voice_folder(data) / "en_GB-alba-medium.onnx").exists()
    assert not environment.installed(data)
    # uv missing and a failed build are said, with their own exit code.
    said = []
    assert environment.install(data, say=said.append, which=lambda name: None) == 7 and said[-1] == app_words.UV_MISSING
    said = []
    assert environment.install(data, say=said.append, run=lambda *a, **k: Done(2, err="no wheel"), which=lambda name: "/uv", environ={}) == 7
    assert said[-1] == words.VOICE_BUILD_FAILED.format(reason="no wheel")
    # A fetch that fails is said and keeps no part file.
    def broken(request, timeout=None):
        raise OSError("no route")
    said = []
    assert environment.install(data, say=said.append, run=uv_run([]), which=lambda name: "/uv", environ={}, opener=broken) == 8
    assert said[-1] == words.VOICE_FETCH_FAILED.format(reason="OSError: no route")


def test_ruling_3_the_revision_and_the_two_checksums_stand_together_in_one_place():
    assert re.fullmatch(r"[0-9a-f]{40}", environment.REVISION)
    assert sorted(environment.FILES) == ["en_GB-alba-medium.onnx", "en_GB-alba-medium.onnx.json"]
    assert all(re.fullmatch(r"[0-9a-f]{64}", sha) for sha in environment.FILES.values())


def test_15_8_ruling_34_piper_is_its_own_program_the_app_gains_no_package_and_never_imports_it():
    project = tomllib.loads((REPO / "pyproject.toml").read_text(encoding="utf-8"))
    assert not [d for d in project["project"]["dependencies"] if re.match(r"(piper|onnxruntime)", d)]
    lock = (REPO / "uv.lock").read_text(encoding="utf-8")
    assert 'name = "piper-tts"' not in lock and 'name = "onnxruntime"' not in lock
    voice_project = tomllib.loads((environment.WORKER_FOLDER / "pyproject.toml").read_text(encoding="utf-8"))
    assert voice_project["project"]["dependencies"] == ["piper-tts==1.8.0"] and voice_project["tool"]["uv"]["package"] is False
    for path in (REPO / "openconsult").rglob("*.py"):
        if environment.WORKER_FOLDER in path.parents:
            continue
        assert not re.search(r"^\s*(import|from)\s+(piper|onnxruntime)\b", path.read_text(encoding="utf-8"), re.M), path


def test_rule_9_notice_holds_each_package_of_the_voice_s_lock_and_the_voice():
    notice = (REPO / "NOTICE").read_text(encoding="utf-8")
    lock = tomllib.loads((environment.WORKER_FOLDER / "uv.lock").read_text(encoding="utf-8"))
    packages = [(p["name"], p["version"]) for p in lock["package"] if p["name"] != "openconsult-alba-voice"]
    assert len(packages) == 7
    for name, version in packages:
        assert f"  {name} {version} " in notice, name
    assert environment.REVISION in notice and "en_GB-alba-medium" in notice and "CC BY 4.0" in notice


def made_worker(tmp_path, body):
    script = tmp_path / "made_worker.py"
    script.write_text(textwrap.dedent(f"""
        import os, sys
        sys.path.insert(0, {str(FRAMES)!r})
        from frames import read_frame, write_frame
        out = os.fdopen(os.dup(1), "wb")
        write_frame(out, {{"type": "ready", "piper": "1.8.0", "sha256": "made", "revision": "r", "rate": 22050, "load_s": 0}})
        while True:
            frame = read_frame(sys.stdin.buffer)
            if frame is None:
                break
            header, _ = frame
    """) + textwrap.indent(textwrap.dedent(body), "    "), encoding="utf-8")
    return [sys.executable, str(script)]


def test_10_4_the_door_gives_sound_or_a_failure_with_its_reason_and_never_raises(tmp_path):
    command = made_worker(tmp_path, """
        if header.get("text") == "die":
            sys.exit(3)
        write_frame(out, {"type": "sound", "rate": 22050, "samples": 4, "seconds": 0.01}, b"\\x01\\x00" * 4)
    """)
    door = voice.WorkerVoice(tmp_path / "data", environ={}, command=command)
    assert door.state == voice.STOPPED and door.ready() == words.VOICE_OFF
    door.start()
    assert door.ready() is None and door.stamp == {"piper": "1.8.0", "sha256": "made", "revision": "r"}
    sound = door.speak("Where is the pain?")
    assert sound.ok and sound.pcm == b"\x01\x00" * 4 and sound.rate == 22050 and sound.error is None
    died = door.speak("die")
    assert not died.ok and died.error.startswith(words.VOICE_STOPPED.format(reason="")) and door.state == voice.FAILED
    again = door.speak("Where is the pain?")                    # not started again by itself
    assert not again.ok and door.state == voice.FAILED
    door.close()
    # Not installed: a failure that says so, from a door with nothing behind it.
    assert voice.make_voice(tmp_path / "empty").speak("x") == voice.Sound(False, error=words.VOICE_NOT_INSTALLED)


def test_R30_a_sentence_that_takes_longer_than_the_limit_is_a_failure_not_a_wait(tmp_path, monkeypatch):
    monkeypatch.setattr(voice, "WORKER_REQUEST_S", 0.5)
    command = made_worker(tmp_path, """
        import time
        time.sleep(5)
    """)
    door = voice.WorkerVoice(tmp_path / "data", environ={}, command=command)
    door.start()
    assert door.ready() is None
    sound = door.speak("Where is the pain?")
    assert not sound.ok and sound.make_s < 3 and door.state == voice.FAILED
    door.close()
    assert voice.WORKER_REQUEST_S == 0.5 and not set(environment.worker_env({name: "k" for name in KEY_NAMES})) & set(KEY_NAMES)
