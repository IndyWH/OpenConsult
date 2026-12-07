"""The sentence of ruling 35 (spec 15.15): when a speech choice of this
computer runs on the processor on a machine where the app counted on a
card, the owner's sentence is shown on the Start screen, on the live page
and under This machine in Settings, and Start is still offered. A made
worker says where it runs; no model, no card, no sound."""

from dataclasses import replace

import pytest

from openconsult import words
from openconsult.speech import where
from openconsult.speech.choices import NEMOTRON, SPEECHMATICS, WHISPERX_PYANNOTE
from openconsult.speech.door import Door as SpeechDoor
from tests.fakes import MadeUpWorker
from tests.test_start import PATIENT, TICKS, app_with

OWNERS = ("Transcription is running on the processor, because the graphics card could not be used. Lines may come late. "
          "Close the app, restart the computer and start the app again.")


def made_door(choice, device):
    door = SpeechDoor(choice, make_worker=MadeUpWorker, installed=lambda: True)
    door._worker = MadeUpWorker(info={"type": "ready", "models": {}, "versions": {}, "device": device})
    door._worker.wait_ready()                                   # as after the first open: the worker said where it runs
    return door


def test_ruling_35_the_owner_s_sentence_letter_for_letter():
    assert words.TRANSCRIBING_ON_PROCESSOR == OWNERS


@pytest.mark.parametrize("case, device, shown", [
    ("suitable", "cpu", True), ("smaller", "cpu", True), ("unreadable", "cpu", True),    # a card the app counted on
    ("none", "cpu", False), ("mac", "cpu", False),                                       # no card: the processor is expected
    ("suitable", "cuda", False),
])
def test_ruling_35_a_local_choice_on_the_processor_where_there_is_a_card(case, device, shown):
    assert where.on_processor(case, made_door(NEMOTRON, device)) is shown
    assert (where.sentence(case, [made_door(WHISPERX_PYANNOTE, device)]) == OWNERS) is shown


def test_ruling_35_nothing_is_said_before_the_worker_has_said_where_it_runs_nor_for_a_cloud_choice():
    not_ready = SpeechDoor(NEMOTRON, make_worker=MadeUpWorker, installed=lambda: True)
    assert not where.on_processor("suitable", not_ready) and not where.on_processor("suitable", None)
    assert not where.on_processor("suitable", made_door(SPEECHMATICS, "cpu"))


def _start(tmp_path, clock, machine):
    app, client = app_with(tmp_path, clock, machine)
    app.state.parts.doors[NEMOTRON.name]._worker = made_door(NEMOTRON, "cpu")._worker
    assert client.post("/patients", data=PATIENT).status_code == 303
    return app, client


def test_ruling_35_the_start_screen_and_this_machine_say_it_and_start_is_still_offered(tmp_path, clock, machine):
    app, client = _start(tmp_path, clock, machine)
    page = client.get("/consultations/start/1").text.replace("&#39;", "'")
    assert 'id="processor-sentence">' + OWNERS in page and 'id="start" aria-describedby="start-refusal" >' in page
    assert OWNERS in client.get("/settings").text.replace("&#39;", "'")
    # The live page carries the flag in its state, and the sentence the page shows by itself.
    started = client.post("/consultations/start/1", data=TICKS)
    assert started.status_code == 303
    consultation = app.state.parts.running[1]
    assert consultation.page_state()["processor"] is True
    live = client.get("/consultations/1").text.replace("&#39;", "'")
    assert '<p class="failed" id="processor-sentence" hidden>' + OWNERS in live


def test_ruling_35_on_a_machine_with_no_card_neither_page_says_it(tmp_path, clock, machine):
    # The live page's flag reads the same function (where.on_processor), pinned for "none" and "mac" above.
    app, client = _start(tmp_path, clock, replace(machine, case="none"))
    assert OWNERS not in client.get("/consultations/start/1").text.replace("&#39;", "'")
    assert OWNERS not in client.get("/settings").text.replace("&#39;", "'")
