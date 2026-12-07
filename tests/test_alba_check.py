"""The section Alba of Settings and the sound check (spec 15.15, rulings 6,
10 and 13; 7.3; R15, R31; V1_LESSONS 1.8 and 4.18; the details of run 11a).
The measuring on made sound of known delay, level and tail; the verdict,
where the doctor's No rules; the check as its socket runs it, kept with
the names of the speaker and the microphone and nothing of the sound;
each refusal with its sentence; the tick that saves by itself and holds
from the next consultation; each state of the section. A made voice, no
sound card."""

from __future__ import annotations

import json
import re
from array import array
from datetime import datetime

import pytest

from openconsult import words as app_words
from openconsult.alba import words
from openconsult.alba.checks import Checks
from openconsult.alba.silence import TAIL_CEILING_S
from openconsult.alba.soundcheck import (HEARD_DB, LISTEN_AFTER_S, MIC_REFUSED, NOT_CLEAR, NOT_HEARD, PLAY_FAILED, ROOM_S, TAIL_LONG,
                                         Measured, SoundCheck, measure, verdict)
from openconsult.alba.voice import NotInstalled
from openconsult.app import build_app
from openconsult.db import open_database
from openconsult.settings import store
from tests.alba_made import RATE as HER_RATE, MadeVoice
from tests.conftest import PORT, browser, log_in, set_up, text_of
from tests.fakes import FakeEngine
from tests.test_loudness import noise, sine
from tests.test_sound import socket_to

RATE = 48000


def pcm(*pieces: bytes) -> array:
    found = array("h")
    for piece in pieces:
        found.frombytes(piece)
    return found


# Her made sentence: bursts of tone with gaps between, as speech has, ending on a burst; 2.0 s in all.
PATTERN = [(0.2, True), (0.1, False), (0.4, True), (0.3, False), (0.1, True), (0.2, False), (0.3, True), (0.0, False), (0.4, True)]


def bursts(level, rate, gap_level=None, seed=10):
    out = b""
    for k, (seconds, on) in enumerate(PATTERN):
        if on:
            out += sine(seconds, level, rate=rate, hz=300.0)
        elif seconds:
            out += noise(seconds, gap_level, rate=rate, seed=seed + k) if gap_level is not None else bytes(2 * int(seconds * rate))
    return out


def test_ruling_6_the_three_measures_on_made_sound_of_known_delay_level_and_tail():
    her = pcm(bursts(-12, HER_RATE))
    # The room at -60 dBFS for 1 s; her sound arrives 0.3 s after the hand-over at -20 dBFS, for her 2 s, and hangs 0.4 s
    # at -35 dBFS; then the room again.
    mic = pcm(noise(1.0, -60, rate=RATE), noise(0.3, -60, rate=RATE, seed=2), bursts(-20, RATE, gap_level=-60),
              noise(0.4, -35, rate=RATE, seed=3), noise(2.0, -60, rate=RATE, seed=4))
    handed, ended = RATE * 1, RATE * 1 + round(2.0 * RATE)          # the page said ended at her length after the hand-over
    m = measure(mic, RATE, handed, ended, her, HER_RATE)
    assert m.room_db == pytest.approx(-60, abs=1) and m.level_db > -26 and m.heard
    assert m.delay_s == pytest.approx(0.3, abs=0.02)
    assert m.tail_s == pytest.approx(0.7, abs=0.11)                 # 0.3 s of her still sounding, then 0.4 s of hang
    # Not heard: the microphone heard the room alone.
    quiet = measure(pcm(noise(1.0, -60, rate=RATE), noise(4.0, -60, rate=RATE, seed=5)), RATE, handed, ended, her, HER_RATE)
    assert not quiet.heard and quiet.level_db < quiet.room_db + HEARD_DB and quiet.tail_s == 0.0
    # A microphone of pure zeros has a room at the floor, not at minus infinity, and hears nothing.
    zeros = measure(array("h", bytes(2 * RATE * 5)), RATE, handed, ended, her, HER_RATE)
    assert not zeros.heard and zeros.room_db == -90.0
    # A tail that never comes back to the room's level is as long as was heard after the end.
    hanging = measure(pcm(noise(1.0, -60, rate=RATE), sine(5.0, -20, rate=RATE, hz=300.0)), RATE, handed, ended, her, HER_RATE)
    assert hanging.tail_s == pytest.approx(3.0, abs=0.01) and hanging.tail_s > TAIL_CEILING_S


GOOD = Measured(room_db=-60.0, level_db=-20.0, heard=True, delay_s=0.3, tail_s=0.4)


@pytest.mark.parametrize("measured, answer, page, passed, kind, sentence", [
    (GOOD, "yes", None, True, None, words.CHECK_PASSED),
    (GOOD, "no", None, False, NOT_CLEAR, words.CHECK_NOT_CLEAR),                       # the doctor's No rules
    (Measured(-60.0, -58.0, False, 0.0, 0.0), "yes", None, False, NOT_HEARD, words.CHECK_NOT_HEARD),
    (Measured(-60.0, -20.0, True, 0.3, 1.6), "yes", None, False, TAIL_LONG,
     words.CHECK_TAIL_LONG.format(tail="1.6", ceiling="1.5")),
    (Measured(-60.0, -20.0, True, 0.3, TAIL_CEILING_S), "yes", None, True, None, words.CHECK_PASSED),   # at the ceiling: passes
    (None, None, (PLAY_FAILED, "made: no sound"), False, PLAY_FAILED, words.CHECK_PLAY_FAILED.format(reason="made: no sound")),
    (None, None, (MIC_REFUSED, "made: refused"), False, MIC_REFUSED, words.CHECK_MIC_REFUSED.format(reason="made: refused")),
])
def test_ruling_6_the_check_passes_on_yes_heard_and_a_tail_at_or_under_its_ceiling_and_each_failing_has_its_sentence(
        measured, answer, page, passed, kind, sentence):
    assert verdict(measured, answer, page) == (passed, kind, sentence)


def check_on(db_folder):
    return Checks(open_database(db_folder / "openconsult.db"))


def test_ruling_6_a_check_from_room_to_answer_is_kept_with_the_names_and_nothing_of_the_sound(tmp_path):
    checks = check_on(tmp_path)
    voice = MadeVoice()
    run = SoundCheck(voice, checks)
    assert not run.piece(bytes(2 * RATE)) and run.handed is None                # no rate yet: nothing kept, nothing due
    run.begin(RATE)
    run.devices("Made speaker", "Made microphone")
    assert not run.piece(noise(ROOM_S / 2, -60, rate=RATE))
    assert run.piece(noise(ROOM_S / 2, -60, rate=RATE, seed=2))                 # the room heard: her sound is due
    sound = run.hand()
    assert sound.ok and voice.spoken == [words.SOUND_CHECK] and run.handed == round(ROOM_S * RATE)
    assert run.hand() is None                                                   # handed once
    run.page_said("played")
    run.piece(sine(sound.seconds, -20, rate=RATE, hz=300.0))
    run.page_said("ended")
    assert run.awaiting_answer and run.finish() is None
    run.answered("yes")
    assert run.finish() is None                                                 # still listening for the tail
    run.piece(noise(LISTEN_AFTER_S, -60, rate=RATE, seed=3))
    result = run.finish()
    row = checks.get(result["check"])
    assert result["type"] == "result" and result["sentence"] in (words.CHECK_PASSED, words.CHECK_NOT_HEARD)
    assert (row["speaker"], row["microphone"], row["answer"]) == ("Made speaker", "Made microphone", "yes")
    assert set(row) == {"id", "at", "speaker", "microphone", "heard", "level_db", "room_db", "delay_s", "tail_s", "answer", "passed",
                        "failure", "voice"}                                     # figures and names: no sound
    assert run.finish() is None                                                 # said once
    # A page that cannot play: the check ends there, with no answer asked.
    failing = SoundCheck(MadeVoice(), checks)
    failing.begin(RATE)
    failing.piece(noise(ROOM_S, -60, rate=RATE))
    failing.hand()
    failing.page_said("failed", "the page held her sound")
    assert not failing.awaiting_answer
    assert failing.finish()["sentence"] == words.CHECK_PLAY_FAILED.format(reason="the page held her sound")
    # The browser's names missing: kept as not told.
    refused = SoundCheck(MadeVoice(), checks)
    refused.page_said("mic_refused", "made: refused")
    out = checks.get(refused.finish()["check"])
    assert (out["speaker"], out["microphone"], out["failure"]) == (words.NOT_TOLD, words.NOT_TOLD, MIC_REFUSED)


def app_with(tmp_path, clock, machine, voice=None, on=True):
    voice = voice if voice is not None else MadeVoice()
    app = build_app(store.build(tmp_path, PORT), machine=machine, clock=clock,
                    engines={"vllm": FakeEngine(version=None), "ollama": FakeEngine()}, voice=voice)
    app.state.parts.stored.set_alba_voice(on)
    client = browser(app)
    set_up(client)
    log_in(client)
    return app, client, voice


def section(client) -> str:
    return client.get("/settings").text.split('<section class="pane" id="alba">', 1)[1].split("</section>", 1)[0]


def test_ruling_6_the_check_on_its_own_socket_hands_her_sentence_asks_the_doctor_and_keeps_the_result(tmp_path, clock, machine):
    app, client, voice = app_with(tmp_path, clock, machine)
    p = app.state.parts
    with socket_to(client, "/settings/alba/check") as socket:
        socket.send_text(json.dumps({"type": "capture", "echo_cancellation": False, "noise_suppression": False, "auto_gain": False,
                                     "rate": RATE}))
        socket.send_text(json.dumps({"type": "devices", "speaker": "Made speaker", "microphone": "Made microphone"}))
        socket.send_bytes(noise(ROOM_S, -60, rate=RATE))
        header = json.loads(socket.receive_text())
        her = socket.receive_bytes()
        assert header["type"] == "alba" and header["rate"] == HER_RATE and len(her) == 2 * round(header["sound_s"] * HER_RATE)
        socket.send_text(json.dumps({"type": "alba", "event": "played"}))
        socket.send_bytes(sine(header["sound_s"], -20, rate=RATE, hz=300.0))
        socket.send_text(json.dumps({"type": "alba", "event": "ended"}))
        assert json.loads(socket.receive_text()) == {"type": "ask"}
        socket.send_text(json.dumps({"type": "answer", "answer": "no"}))
        socket.send_bytes(noise(LISTEN_AFTER_S, -60, rate=RATE, seed=2))
        result = json.loads(socket.receive_text())
    assert result["type"] == "result" and not result["passed"] and result["sentence"] == words.CHECK_NOT_CLEAR
    row = p.alba_checks.get(result["check"])
    assert (row["speaker"], row["microphone"], row["answer"], row["failure"], row["passed"]) == (
        "Made speaker", "Made microphone", "no", NOT_CLEAR, 0)
    assert voice.spoken == [words.SOUND_CHECK] and p.alba_checks.last_passed() is None
    assert p.db.query("SELECT detail FROM audit_log WHERE event = 'alba.check'")[0]["detail"] == "failed: no"
    assert not app.state.alba_checking


@pytest.mark.parametrize("how, sentence", [
    ("not installed", words.VOICE_NOT_INSTALLED),
    ("off", words.VOICE_OFF),
    ("failed", words.VOICE_STOPPED.format(reason="made: it died")),
    ("consultation", words.CHECK_WAITS),
    ("another check", words.CHECK_RUNNING),
])
def test_R15_the_check_is_refused_with_its_sentence_and_its_press_is_off_with_the_reason(tmp_path, clock, machine, how, sentence):
    voice = NotInstalled() if how == "not installed" else MadeVoice()
    app, client, _ = app_with(tmp_path, clock, machine, voice=voice, on=how != "off")
    p = app.state.parts
    if how == "failed":
        voice.state, voice.reason = "failed", "made: it died"
    if how == "consultation":
        p.logins.consultation_running = True          # her voice would enter that consultation's recording
    if how == "another check":
        app.state.alba_checking = True
    with socket_to(client, "/settings/alba/check") as socket:
        assert json.loads(socket.receive_text()) == {"type": "refused", "sentence": sentence}
    if how != "another check":
        assert re.search(r'id="run-alba-check" aria-describedby="alba-check-reason" disabled data-reason="[^"]+"', section(client))
        assert f'id="alba-check-reason">{sentence}<' in section(client).replace("&#39;", "'")
    assert p.alba_checks.last() is None


def test_ruling_10_and_47_the_tick_saves_by_itself_starts_the_voice_and_goes_to_the_check(tmp_path, clock, machine):
    app, client, voice = app_with(tmp_path, clock, machine, on=False)
    p = app.state.parts
    voice.state = "stopped"
    assert 'name="voice" value="on">' in section(client) and words.HOLDS_FROM_NEXT in section(client)
    on = client.post("/settings/alba-voice", data={"voice": "on"})
    assert on.status_code == 303 and on.headers["location"] == "/settings?done=alba-check-next#alba-check"
    assert p.stored.alba_voice and voice.state == "ready"
    assert words.SAVED_NOW_CHECK in client.get("/settings?done=alba-check-next").text
    # Switched off while a consultation runs: that consultation keeps the voice it started with, so the worker stays.
    p.logins.consultation_running = True
    off = client.post("/settings/alba-voice", data={})
    assert off.headers["location"] == "/settings?done=alba-voice#alba" and not p.stored.alba_voice and voice.state == "ready"
    p.logins.consultation_running = False
    client.post("/settings/alba-voice", data={"voice": "on"})
    client.post("/settings/alba-voice", data={})
    assert voice.state == "stopped"
    events = [r["detail"] for r in p.db.query("SELECT detail FROM audit_log WHERE event = 'alba.voice' ORDER BY id")]
    assert events == ["on", "off", "on", "off"]
    # With a check passed, switching on goes back to the section, saved.
    p.alba_checks.add(speaker="Made speaker", microphone="Made microphone", answer="yes", passed=True)
    assert client.post("/settings/alba-voice", data={"voice": "on"}).headers["location"] == "/settings?done=alba-voice#alba"


def test_ruling_10_the_tick_cannot_switch_on_a_voice_that_is_not_installed(tmp_path, clock, machine):
    app, client, _ = app_with(tmp_path, clock, machine, voice=NotInstalled(), on=False)
    refused = client.post("/settings/alba-voice", data={"voice": "on"})
    assert refused.status_code == 400 and words.VOICE_NOT_INSTALLED in text_of(refused)
    assert not app.state.parts.stored.alba_voice


def test_ruling_10_R31_each_state_of_the_section_after_teaching_and_no_control_for_the_face_or_auto_mode(tmp_path, clock, machine):
    app, client, voice = app_with(tmp_path / "a", clock, machine, voice=NotInstalled(), on=False)
    page = client.get("/settings").text
    assert page.index('id="teaching"') < page.index('id="alba"') < page.index('id="thresholds"')
    shown = section(client).replace("&#39;", "'")
    assert words.VOICE_NOT_INSTALLED in shown and words.INSTALL_WITH in shown and 'value="on" aria-describedby="alba-not-installed" disabled>' in shown
    assert words.NO_CHECK_YET in shown and words.SECTION_LINE in shown
    assert not re.search(r"face|auto", shown, re.I)
    assert "/static/alba-check.js" in page and 'id="alba-check-words"' in page
    # Installed, on: the newest check, passed or failed, with its date (ruling 23; restated in run 11b, which shows a
    # newer failed check where run 11a showed the last that passed). A failed one gives its way in its own sentence.
    app, client, voice = app_with(tmp_path / "b", clock, machine)
    p = app.state.parts
    p.alba_checks.add(speaker=words.NOT_TOLD, microphone="Made microphone", answer="yes", passed=True)
    p.alba_checks.add(speaker="Another speaker", microphone="Made microphone", answer="no", passed=False, failure="no")
    shown = section(client).replace("&#39;", "'")
    date = app_words.plain_date(datetime.fromisoformat(p.alba_checks.newest()["at"]))
    assert words.CHECK_FAILED_ON.format(date=date, speaker="Another speaker", microphone="Made microphone") in shown
    assert words.CHECK_NOT_CLEAR in shown and "Passed on" not in shown
    # A later check that passed is shown in its place; a speaker the browser did not name is said plainly.
    p.alba_checks.add(speaker=words.NOT_TOLD, microphone="Made microphone", answer="yes", passed=True)
    shown = section(client).replace("&#39;", "'")
    date = app_words.plain_date(datetime.fromisoformat(p.alba_checks.last_passed()["at"]))
    assert words.CHECK_PASSED_ON.format(date=date, speaker=words.NOT_TOLD, microphone="Made microphone") in shown
    assert words.CHECK_NOT_CLEAR not in shown
    assert words.SPEAKER_NOT_TOLD in shown and 'value="on" checked>' in shown
    assert words.VOICE_IS_INSTALLED.format(voice="en_GB-alba-medium", version="1.8.0") in shown
    assert 'id="run-alba-check" disabled data-reason=""' in shown            # the press is the script's to switch on
