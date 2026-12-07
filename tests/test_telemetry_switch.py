"""The telemetry switch of onnxruntime (15.15, ruling 31): the one place that
gives a helper program its environment sets it, whatever the app's own
environment holds, so every process started from a helper environment
carries it: the workers, and the fetch run of each install.
Nothing here starts a process; every run is made."""

from types import SimpleNamespace

import pytest

from openconsult.alba import environment as alba_environment
from openconsult.bench.speech import commands as bench_speech
from openconsult.guidelines import environment as guidelines_environment
from openconsult.speech import environment
from openconsult.speech.choices import NEMOTRON, SPEECHMATICS, WHISPERX_PYANNOTE
from openconsult.speech.door import make_door

SWITCH = "ORT_DISABLE_TELEMETRY"
APPS = [{}, {SWITCH: "0"}, {SWITCH: "1"}, {SWITCH: "", "PATH": "x"}]


@pytest.mark.parametrize("apps", APPS)
def test_ruling_31_every_environment_handed_to_a_helper_holds_the_switch_whatever_the_apps_holds(tmp_path, apps):
    before = dict(apps)
    assert environment.helper_env(apps)[SWITCH] == "1"
    assert environment.worker_env(apps)[SWITCH] == "1"
    assert environment.worker_env(apps, SPEECHMATICS.key, "made-up-key")[SWITCH] == "1"
    assert alba_environment.worker_env(apps)[SWITCH] == "1"                       # Alba's voice: Piper holds the library
    assert guidelines_environment.worker_env(tmp_path, apps)[SWITCH] == "1"
    for choice in (WHISPERX_PYANNOTE, NEMOTRON):                                   # the door's own worker, as the app makes it
        assert make_door(tmp_path, choice, environ=apps)._make_worker().env[SWITCH] == "1"
    assert apps == before                                                          # the app's own environment is not changed
    assert environment.helper_env({"PATH": "x"})["PATH"] == "x"


class MadeRun:
    """Takes the environment of each run and answers as the scripts do."""

    def __init__(self, stdout: str):
        self.envs, self.stdout = [], stdout

    def __call__(self, command, env=None, **_):
        self.envs.append(env)
        return SimpleNamespace(returncode=0, stdout=self.stdout, stderr="Installed")


def _uv(name):
    return "/made/uv"


def test_ruling_31_the_fetch_run_of_each_install_carries_the_switch(tmp_path):
    apps = {SWITCH: "0", "PATH": "x"}
    run = MadeRun('{"ok": true, "model": "made", "bytes": 1, "fetched": false}\n')
    assert environment.build(tmp_path / "a", WHISPERX_PYANNOTE, run=run, which=_uv, environ=apps).ok
    assert len(run.envs) == 2 and run.envs[1][SWITCH] == "1"                      # the models' fetch run (uv sync loads no library)
    run = MadeRun('{"ok": true, "bytes": 1, "fetched": false, "revision": "made"}\n')
    assert guidelines_environment.install(tmp_path / "b", run=run, which=_uv, environ=apps, say=lambda line: None) == 0
    assert len(run.envs) == 2 and run.envs[1][SWITCH] == "1"
    data = tmp_path / "c"
    python = environment.python(data, NEMOTRON)
    python.parent.mkdir(parents=True)
    python.write_text("")
    run = MadeRun('{"ok": true, "model": "made", "bytes": 1, "fetched": false}\n')
    assert bench_speech.speech_fetch(data, say=lambda line: None, run=run, environ=apps) == 0
    assert len(run.envs) == 1 and run.envs[0][SWITCH] == "1"                       # the bench's fetch for the tied pair
    assert apps[SWITCH] == "0"
