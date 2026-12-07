"""The stand-in's voice program (spec 15.15, rulings 31, 33, 34 and 38; the
details of run 11b): standin-install fetches the two open files once each
with no token, skips a file that matches, deletes one that does not, and
refuses the repo and any data folder; nothing of the stand-in names the
gated weights; the worker's environment holds every setting; the worker
pins itself to the efficiency cores where the processor names them; its
config points the wheel at the two local files alone. Made openers, made
files and made modules: nothing is fetched and no voice speaks."""

import hashlib
import importlib.util
import json
import subprocess
import sys
import types
from pathlib import Path

import pytest

from openconsult.bench.standin import install, words
from openconsult.bench.standin import voice as standin_voice

WORKER = install.PROJECT / "worker.py"


def load_worker():
    spec = importlib.util.spec_from_file_location("standin_worker_under_test", WORKER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class MadeAnswer:
    def __init__(self, data):
        self.data, self.at = data, 0

    def read(self, n):
        piece, self.at = self.data[self.at:self.at + n], self.at + n
        return piece

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def made_files(monkeypatch, contents):
    """The two pins set to made bytes, so the made opener can serve them."""
    pinned = {name: (rev, path, hashlib.sha256(contents[name]).hexdigest(), len(contents[name]))
              for name, (rev, path, _, _) in install.FILES.items()}
    monkeypatch.setattr(install, "FILES", pinned)


def test_ruling_33_the_install_fetches_each_open_file_once_with_no_token_and_skips_a_match(tmp_path, monkeypatch):
    contents = {"model.safetensors": b"made weights", "tokenizer.json": b"{\"made\": 1}"}
    made_files(monkeypatch, contents)
    asked = []

    def opener(request, timeout):
        asked.append((request.full_url, dict(request.header_items())))
        return MadeAnswer(contents[request.full_url.rsplit("/", 1)[1]])

    report = install.fetch_weights(tmp_path, opener)
    assert report["ok"] and report["fetched"] and len(asked) == 2
    for url, headers in asked:
        assert url.startswith("https://huggingface.co/kyutai/pocket-tts-without-voice-cloning/resolve/")
        assert set(headers) == {"User-agent"}                       # no token, no account: the one header
    assert [u.split("/")[6] for u, _ in asked] == [install.FILES[n][0] for n in install.FILES]   # each at its pinned revision
    asked.clear()
    assert install.fetch_weights(tmp_path, opener)["fetched"] is False and asked == []          # there and matching: skipped


def test_ruling_33_a_fetched_file_that_does_not_match_is_deleted(tmp_path, monkeypatch):
    made_files(monkeypatch, {"model.safetensors": b"made weights", "tokenizer.json": b"{}"})
    report = install.fetch_weights(tmp_path, lambda request, timeout: MadeAnswer(b"other bytes"))
    assert not report["ok"] and report["error"] == words.MISMATCH
    assert not (install.weights(tmp_path) / "model.safetensors").exists()


def test_ruling_33_the_program_never_goes_in_the_repo_or_a_data_folder(tmp_path, monkeypatch):
    monkeypatch.setattr(install.paths, "default_data_folder", lambda: tmp_path / "app-data")
    data = tmp_path / "made-data"
    data.mkdir()
    (data / install.DATABASE).write_bytes(b"")
    ran, said = [], []
    for folder in (install.REPO / "made", tmp_path / "app-data" / "x", data / "inside"):
        assert install.install(folder, said.append, run=lambda *a, **k: ran.append(a)) == 2
    assert ran == [] and all(line.startswith("The stand-in's voice program may not go in") for line in said)
    assert install.refused(tmp_path / "a-folder-of-its-own") is None


def test_ruling_34_nothing_of_the_stand_in_names_the_gated_weights():
    folder = install.HERE
    for path in [*folder.rglob("*.py"), *folder.rglob("*.toml"), *folder.rglob("*.json")]:
        text = path.read_text(encoding="utf-8")
        assert "kyutai/pocket-tts/" not in text and "kyutai/pocket-tts@" not in text, path


def test_ruling_31_the_worker_s_environment_holds_every_setting_and_no_token(tmp_path):
    env = standin_voice.worker_env(tmp_path, {"HF_TOKEN": "made", "HUGGING_FACE_HUB_TOKEN": "made", "HF_TOKEN_PATH": "made",
                                              "PATH": "/made/bin", "CUDA_VISIBLE_DEVICES": "0"})
    assert not {"HF_TOKEN", "HUGGING_FACE_HUB_TOKEN", "HF_TOKEN_PATH"} & set(env)
    assert env["ORT_DISABLE_TELEMETRY"] == "1" and env["HF_HUB_OFFLINE"] == "1" and env["CUDA_VISIBLE_DEVICES"] == ""
    for name in ("HF_HUB_DISABLE_TELEMETRY", "HF_HUB_DISABLE_UPDATE_CHECK", "HF_HUB_DISABLE_XET", "DO_NOT_TRACK"):
        assert env[name] == "1"
    for name in ("HF_HOME", "XDG_CACHE_HOME", "XDG_CONFIG_HOME", "TORCH_HOME"):
        assert Path(env[name]).is_relative_to(tmp_path)
    assert env["PYTHON_KEYRING_BACKEND"] == "keyring.backends.null.Keyring" and env["PATH"] == "/made/bin"


def test_the_worker_pins_itself_to_the_efficiency_cores_where_named_and_else_runs_on_all(tmp_path, monkeypatch):
    worker = load_worker()
    assert worker.cores_of("16-31") == set(range(16, 32)) and worker.cores_of("0,2-3") == {0, 2, 3}
    named = tmp_path / "cpus"
    named.write_text("16-31\n")
    pinned = []
    monkeypatch.setattr(worker, "EFFICIENCY_CORES", str(named))
    monkeypatch.setattr(worker.os, "sched_setaffinity", lambda pid, cores: pinned.append(cores), raising=False)
    assert worker.pin() == "efficiency cores 16-31" and pinned == [set(range(16, 32))]
    monkeypatch.setattr(worker, "EFFICIENCY_CORES", str(tmp_path / "absent"))
    assert worker.pin() == "all cores" and len(pinned) == 1


def test_ruling_34_the_worker_s_config_names_the_two_local_files_and_no_hub_path(tmp_path, monkeypatch):
    worker = load_worker()
    wheel = tmp_path / "wheel" / "pocket_tts"
    (wheel / "config").mkdir(parents=True)
    config = {"weights_path": "hf://kyutai/gated/model.safetensors@x", "weights_path_without_voice_cloning": "hf://kyutai/open@y",
              "flow_lm": {"lookup_table": {"tokenizer_path": "hf://kyutai/open/tokenizer.json@z"}}}
    (wheel / "config" / "english.yaml").write_text(json.dumps(config))
    monkeypatch.setitem(sys.modules, "pocket_tts", types.SimpleNamespace(__file__=str(wheel / "__init__.py")))
    monkeypatch.setitem(sys.modules, "yaml", types.SimpleNamespace(safe_load=lambda fh: json.loads(fh.read()),
                                                                   safe_dump=lambda data, fh: fh.write(json.dumps(data))))
    weights = tmp_path / "program" / "weights"
    weights.mkdir(parents=True)
    written = json.loads(Path(worker.open_config(str(weights), str(tmp_path / "program"))).read_text())
    assert written["weights_path"] == str(weights / "model.safetensors")
    assert written["flow_lm"]["lookup_table"]["tokenizer_path"] == str(weights / "tokenizer.json")
    assert "weights_path_without_voice_cloning" not in written and "hf://" not in json.dumps(written)


def test_a_voice_is_a_saved_voice_file_and_the_player_is_pw_play_at_the_default_speaker(tmp_path):
    command = standin_voice.worker_command(tmp_path, tmp_path / "A.safetensors")
    assert command[1] == str(WORKER) and command[-2:] == ["--voice", str(tmp_path / "A.safetensors")]
    # Restated by mail 10 of run 11b. It was: ["/made/pw-play", "--rate", "24000", "--channels", "1", "--format", "s16", "-"],
    # which pw-play refused in the room (it looks for a file's header in sound that has none, and ends).
    assert standin_voice.player_command(24000, lambda name: f"/made/{name}") == [
        "/made/pw-play", "--raw", "--rate", "24000", "--channels", "1", "--format", "s16", "-"]   # no volume, no target: the default
    assert standin_voice.player_command(24000, lambda name: None) is None


class MadePlayer:
    """A made player: its exit, or a closed input, or one that never ends (linked to no speaker)."""

    def __init__(self, exit_code=0, closed=False, never_ends=False):
        self.exit_code, self.never_ends, self.killed, self.got = exit_code, never_ends, False, b""
        player = self

        class Input:
            def write(self, data):
                if closed:
                    raise BrokenPipeError(32, "Broken pipe")
                player.got += data

            def close(self):
                pass

        self.stdin = Input()

    def wait(self, timeout=None):
        if self.never_ends and not self.killed:
            raise subprocess.TimeoutExpired("pw-play", timeout)
        return self.exit_code

    def kill(self):
        self.killed = True


def test_mail_10_the_player_is_tried_once_with_a_moment_of_silence_and_refuses_or_takes_it():
    command = ["/made/pw-play", "--raw", "-"]
    made = MadePlayer(exit_code=0)
    assert standin_voice.try_player(command, popen=lambda c, **kw: made) is True
    assert made.got == bytes(2 * int(24000 * standin_voice.TRY_S)) and not any(made.got)        # silence, and only that
    assert standin_voice.try_player(command, popen=lambda c, **kw: MadePlayer(exit_code=1)) is False   # as in the room
    assert standin_voice.try_player(command, popen=lambda c, **kw: MadePlayer(closed=True)) is False
    never = MadePlayer(never_ends=True)
    assert standin_voice.try_player(command, popen=lambda c, **kw: never) is True and never.killed  # linked to no speaker

    def gone(c, **kw):
        raise FileNotFoundError(c[0])
    assert standin_voice.try_player(command, popen=gone) is False
