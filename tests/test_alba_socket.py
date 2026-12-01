"""Alba on the live page's socket (spec 15.15, rulings 4, 5 and 9; 7.3;
R6, R15; V1_LESSONS 4.19): the consultation holds the voice and the check
in force at its Start; a tap travels as its pass and place; the header
and her sound come back on the same line that carries the microphone's
sound, and from that moment the pieces are silence in the recording; the
page's word ends her span; a refusal is said on the page; a page that
goes ends her speaking. A made voice; no sound card."""

from __future__ import annotations

import json
import wave
from array import array

import pytest

from openconsult.alba import words
from openconsult.app import build_app
from openconsult.settings import store
from openconsult.speech.choices import NEMOTRON
from openconsult.speech.door import Door as SpeechDoor
from tests.alba_made import CHECK, QUESTIONS, MadeVoice, show
from tests.conftest import PORT, browser, log_in, set_up
from tests.fakes import FakeEngine, MadeUpWorker
from tests.test_loudness import square
from tests.test_sound import CAPTURE, socket_to
from tests.test_start import PATIENT, TICKS

PIECE = square(0.25, rate=48000)


def started_app(tmp_path, clock, machine, voice_on=True, check=True):
    worker = MadeUpWorker()
    doors = {NEMOTRON.name: SpeechDoor(NEMOTRON, make_worker=lambda: worker, installed=lambda: True)}
    voice = MadeVoice()
    app = build_app(store.build(tmp_path, PORT), machine=machine, clock=clock,
                    engines={"vllm": FakeEngine(version=None), "ollama": FakeEngine()}, doors=doors, voice=voice)
    p = app.state.parts
    p.stored.set_alba_voice(voice_on)
    if check:
        p.alba_checks.add(speaker=CHECK["speaker"], microphone=CHECK["microphone"], heard=1, tail_s=0.5, answer="yes", passed=True)
    client = browser(app)
    set_up(client)
    log_in(client)
    client.post("/patients", data=PATIENT)
    assert client.post("/consultations/start/1", data=TICKS).status_code == 303
    return app, client, voice


def until(socket, wanted):
    for _ in range(30):
        raw = socket.receive()
        if wanted(raw):
            return raw
    raise AssertionError("the wanted message never came")


def text_of(raw):
    return json.loads(raw["text"]) if raw.get("text") else None


def test_7_3_the_consultation_holds_the_voice_and_the_check_in_force_at_its_start(tmp_path, clock, machine):
    app, client, voice = started_app(tmp_path, clock, machine)
    p = app.state.parts
    row = p.consultations.get(1)
    assert (row["alba_voice"], row["alba_check_id"]) == (1, p.alba_checks.last_passed()["id"])
    p.stored.set_alba_voice(False)                                # switched off during it: the consultation keeps its own
    assert p.running[1].alba.voice_on is True and p.consultations.get(1)["alba_voice"] == 1
    off_app, _, _ = started_app(tmp_path / "off", clock, machine, voice_on=False, check=False)
    off = off_app.state.parts
    assert (off.consultations.get(1)["alba_voice"], off.consultations.get(1)["alba_check_id"]) == (0, None)
    assert off.running[1].page_state()["alba"]["off"] == words.TAP_OFF_AT_START


def test_ruling_4_R6_a_tap_on_the_socket_brings_her_sound_and_the_next_pieces_are_silence_in_the_recording(tmp_path, clock, machine):
    app, client, voice = started_app(tmp_path, clock, machine)
    c = app.state.parts.running[1]
    with socket_to(client, "/consultations/1/sound") as socket:
        socket.send_text(json.dumps(CAPTURE))
        socket.send_text(json.dumps({"type": "devices", "speaker": CHECK["speaker"], "microphone": CHECK["microphone"]}))
        socket.send_bytes(PIECE)
        show(c, 1, QUESTIONS)
        socket.send_text(json.dumps({"type": "ask", "pass": 1, "place": 0}))
        header = text_of(until(socket, lambda raw: (text_of(raw) or {}).get("type") == "alba"))
        sound = until(socket, lambda raw: raw.get("bytes"))["bytes"]
        assert header["span"] == 1 and len(sound) == 2 * round(header["sound_s"] * header["rate"])
        for _ in range(2):
            socket.send_bytes(PIECE)                              # what the microphone hears while she plays
        socket.send_text(json.dumps({"type": "alba", "event": "played", "span": 1}))
        socket.send_text(json.dumps({"type": "alba", "event": "ended", "span": 1, "held": 0}))
        for _ in range(4):
            socket.send_bytes(PIECE)
        until(socket, lambda raw: (text_of(raw) or {}).get("type") == "state" and text_of(raw)["state"]["alba"]["speaking"] is None)
        # A refusal is said on the page (R15): the same question again is asked already.
        socket.send_text(json.dumps({"type": "ask", "pass": 1, "place": 0}))
        refused = text_of(until(socket, lambda raw: (text_of(raw) or {}).get("type") == "alba_refused"))
        assert refused["sentence"] == words.TAP_ASKED
    c.stop()
    with wave.open(str(tmp_path / "recordings" / "consultation_1.wav")) as w:
        kept = array("h", w.readframes(w.getnframes()))
    span = c.alba.said.of(1)
    a, b = round(span[0]["began_s"] * 48000), round(span[0]["silence_to_s"] * 48000)
    assert (a, b) == (12000, 36000 + 24000)                       # from the hand-over to the page's end and the tail of 0.5 s
    assert all(s == 0 for s in kept[a:b]) and all(s != 0 for s in kept[:a]) and all(s != 0 for s in kept[b:])
    assert span[0]["played_s"] == pytest.approx(0.75) and span[1]["how"] == "ended"


def test_ruling_4_the_page_that_plays_going_away_ends_her_speaking(tmp_path, clock, machine):
    app, client, voice = started_app(tmp_path, clock, machine)
    c = app.state.parts.running[1]
    with socket_to(client, "/consultations/1/sound") as socket:
        socket.send_text(json.dumps(CAPTURE))
        socket.send_text(json.dumps({"type": "devices", "speaker": CHECK["speaker"], "microphone": CHECK["microphone"]}))
        show(c, 1, QUESTIONS)
        socket.send_text(json.dumps({"type": "ask", "pass": 1, "place": 3}))
        until(socket, lambda raw: raw.get("bytes"))
    assert c.alba.said.of(1)[-1]["how"] == "page_gone"
