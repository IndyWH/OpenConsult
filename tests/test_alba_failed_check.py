"""A failed sound check takes the taps off (spec 15.15, ruling 23; the
review of run 11b's plan, point 5). Every check is kept, passed or failed.
Where the app knows the speaker and the microphone in use, the newest check
for those two decides; where it does not know them yet, the newest check of
all, and it errs to taps off. A consultation holds the checks as they stood
at its Start. A made voice and a made consultation; no sound."""

from __future__ import annotations

from openconsult.alba import words
from openconsult.alba.checks import Checks
from openconsult.alba.said import Said
from openconsult.alba.speaking import Handed, Speaking
from tests.alba_made import MadeVoice, ready, show, QUESTIONS
from tests.test_live import CAPTURE, room  # noqa: F401 - the fixture
from tests.test_loudness import square

PIECE = square(0.25, rate=48000)
SPEAKER, MIC = "Made speaker", "Made microphone"


def _attach(r, checks: Checks):
    """Her part as Start makes it: the newest check of all, and the newest for the devices, up to Start."""
    c = r.consultation
    newest = checks.newest()
    up_to = newest["id"] if newest else None
    c.alba = Speaking(c, MadeVoice(), Said(r.db), True, newest,
                      check_for=lambda speaker, microphone: checks.newest_for(speaker, microphone, up_to))
    show(c, 1, QUESTIONS)
    return c


def test_ruling_23_the_newest_check_of_all_and_the_newest_for_two_devices_up_to_a_check(room):
    r = room()
    checks = Checks(r.db)
    assert checks.newest() is None and checks.newest_for(SPEAKER, MIC) is None
    first = checks.add(speaker=SPEAKER, microphone=MIC, answer="yes", passed=True)
    second = checks.add(speaker="Other speaker", microphone=MIC, answer="no", passed=False, failure="no")
    third = checks.add(speaker=SPEAKER, microphone=MIC, answer="no", passed=False, failure="not_heard")
    assert checks.newest()["id"] == third and checks.newest()["failure"] == "not_heard"
    assert checks.newest_for(SPEAKER, MIC)["id"] == third
    assert checks.newest_for(SPEAKER, MIC, up_to=second)["id"] == first
    assert checks.newest_for("Other speaker", MIC)["passed"] == 0 and checks.last_passed()["id"] == first


def test_ruling_23_a_failed_newest_check_takes_the_taps_off_with_its_sentence_before_the_devices_are_known(room):
    r = room()
    checks = Checks(r.db)
    checks.add(speaker=SPEAKER, microphone=MIC, answer="yes", passed=True)
    checks.add(speaker=SPEAKER, microphone=MIC, answer="no", passed=False, failure="no")
    c = _attach(r, checks)
    assert c.alba.off_reason() == words.TAP_CHECK_FAILED                   # errs to taps off
    assert words.TAP_CHECK_FAILED == "The last sound check failed. Run it again in Settings, Alba."
    ready(c, devices=False)
    assert c.page_state()["alba"]["off"] == words.TAP_CHECK_FAILED
    c.alba.devices_from(SPEAKER, MIC)                                      # the newest for these two failed too
    assert c.alba.off_reason() == words.TAP_CHECK_FAILED
    refused = c.alba.ask(object(), {"type": "ask", "pass": 1, "place": 0})
    assert refused.sentence == words.TAP_CHECK_FAILED and c.alba.voice.spoken == []


def test_ruling_23_where_the_devices_are_known_the_newest_check_for_them_decides(room):
    r = room()
    checks = Checks(r.db)
    checks.add(speaker=SPEAKER, microphone=MIC, answer="yes", passed=True, tail_s=0.4)
    checks.add(speaker="Other speaker", microphone=MIC, answer="no", passed=False, failure="no")
    c = _attach(r, checks)
    assert c.alba.off_reason() == words.TAP_CHECK_FAILED                   # unknown devices: the newest of all failed
    ready(c)                                                               # the page names the made speaker and microphone
    assert c.alba.off_reason() is None and c.alba.check_in_force()["passed"] == 1
    c.sound(PIECE)
    assert isinstance(c.alba.ask(object(), {"type": "ask", "pass": 1, "place": 0}), Handed)
    # Devices with no check of their own: the taps are off with the sentence of a changed device.
    c.alba.open = None
    c.alba.devices_from("Third speaker", MIC)
    assert c.alba.off_reason() == words.TAP_DEVICE_CHANGED


def test_ruling_23_a_later_passed_check_restores_the_taps_from_the_next_consultation_not_this_one(room):
    r = room()
    checks = Checks(r.db)
    checks.add(speaker=SPEAKER, microphone=MIC, answer="no", passed=False, failure="tail_over", tail_s=2.0)
    c = _attach(r, checks)
    ready(c)
    assert c.alba.off_reason() == words.TAP_CHECK_FAILED
    checks.add(speaker=SPEAKER, microphone=MIC, answer="yes", passed=True)    # run in Settings after this Start
    assert c.alba.off_reason() == words.TAP_CHECK_FAILED                     # this consultation holds what stood at Start
    later = _attach(r, checks)                                               # as the next Start makes it
    later.alba.devices_from(SPEAKER, MIC)
    assert later.alba.off_reason() is None


def test_ruling_23_the_section_shows_a_failed_check_s_way_where_its_row_can_tell_it_whole(tmp_path, clock, machine):
    from tests.test_alba_check import app_with, section
    app, client, _ = app_with(tmp_path, clock, machine)
    checks = app.state.parts.alba_checks
    checks.add(speaker=SPEAKER, microphone=MIC, answer=None, passed=False, failure="play_failed")
    shown = section(client).replace("&#39;", "'")
    assert 'id="alba-check-failed"' in shown and 'id="alba-check-failed-way"' not in shown    # no reason was kept
    checks.add(speaker=SPEAKER, microphone=MIC, answer="yes", passed=False, failure="tail_over", tail_s=2.04)
    shown = section(client).replace("&#39;", "'")
    assert words.CHECK_TAIL_LONG.format(tail="2.0", ceiling="1.5") in shown


def test_ruling_23_a_failed_check_and_its_way_are_drawn_as_a_problem_and_a_passed_check_as_before(tmp_path, clock, machine):
    """Mail 5 of run 11b: a failure is never the faintest thing in the section. The failed check's line and the
    sentence under it carry the page's style for a problem (ruling 35's sentence's), not the faint one."""
    from tests.test_alba_check import app_with, section
    app, client, _ = app_with(tmp_path, clock, machine)
    checks = app.state.parts.alba_checks
    checks.add(speaker=SPEAKER, microphone=MIC, answer="yes", passed=False, failure="tail_over", tail_s=2.04)
    shown = section(client)
    assert '<p class="failed" id="alba-check-failed">' in shown
    assert '<p class="failed" id="alba-check-failed-way">' in shown
    assert 'class="mark" id="alba-check-failed' not in shown
    checks.add(speaker=SPEAKER, microphone=MIC, answer="yes", passed=True, tail_s=0.4)
    shown = section(client)
    assert '<p id="alba-passed">' in shown and 'id="alba-check-failed"' not in shown      # the passed line is unchanged


def test_ruling_23_with_no_check_at_all_the_taps_are_off_as_before(room):
    r = room()
    c = _attach(r, Checks(r.db))
    ready(c)
    assert c.alba.off_reason() == words.TAP_NO_CHECK
    assert c.alba.state()["off"] == words.TAP_NO_CHECK and CAPTURE
