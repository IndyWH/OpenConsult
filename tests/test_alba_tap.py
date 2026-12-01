"""The tap, the sentence that tells the patient, and Stop Alba (spec 15.15,
rulings 4, 5, 9 and 12; R6, R7, R14, R15, R16, R28; V1_LESSONS 4.15, 4.17
and 4.19): the page names a question by its pass and place, the server
takes the words from its own record and speaks only what is fit; the
first tap tells the patient in the same span; one thing at a time; every
refusal is said and audited with no word of the question; a cut question
stays offered; a span ends by the page's word, by Stop Alba from another
page, by the page going, by Stop, or by itself. A made voice and a made
consultation."""

from __future__ import annotations

import pytest

from openconsult.alba import words
from openconsult.alba.said import QUESTION, TELLING
from openconsult.alba.speaking import PAUSE_S, Handed, Refused
from tests.alba_made import CHECK, QUESTIONS, RATE, MadeVoice, attach, ready, show
from tests.test_live import room  # noqa: F401 - the fixture
from tests.test_loudness import square

PIECE = square(0.25, rate=48000)
PAGE, OTHER = object(), object()


def audit_details(r, event):
    return [row["detail"] for row in r.db.query("SELECT detail FROM audit_log WHERE event = ? ORDER BY id", (event,))]


def test_ruling_12_and_13_the_owner_s_two_sentences_letter_for_letter():
    assert words.TELLING == "Hello. I am Alba, a computer voice. Your doctor has asked me to ask you a question."
    assert words.SOUND_CHECK == "This is Alba. This is how I will sound to your patients. One, two, three, four, five."


def test_ruling_12_the_first_tap_tells_the_patient_then_asks_in_one_span_and_the_rows_are_written_before_the_hand_over(room):
    r = room()
    c, voice = attach(r)
    ready(c)
    c.sound(PIECE)
    handed = c.alba.ask(PAGE, {"type": "ask", "pass": 1, "place": 0})
    assert isinstance(handed, Handed) and voice.spoken == [words.TELLING, QUESTIONS[0]]
    telling_s = 0.1 * len(words.TELLING.split())
    assert handed.header == {"type": "alba", "span": 1, "rate": RATE, "sound_s": round(telling_s + PAUSE_S + 0.5, 3),
                             "telling_s": round(telling_s, 3)}
    assert len(handed.pcm) == 2 * round(telling_s * RATE) + 2 * round(PAUSE_S * RATE) + 2 * round(0.5 * RATE)
    rows = c.alba.said.of(c.id)
    assert [(row["n"], row["span"], row["kind"], row["words"], row["pass_n"], row["place"], row["began_s"]) for row in rows] == [
        (1, 1, TELLING, words.TELLING, None, None, 0.25), (2, 1, QUESTION, QUESTIONS[0], 1, 0, 0.25)]
    assert rows[1]["offset_s"] == pytest.approx(telling_s + PAUSE_S) and rows[0]["voice"]
    assert c.silence.span is not None and c.page_state()["alba"]["speaking"]["place"] == 0
    assert audit_details(r, "alba.spoke") == [f"consultation {c.id}: span 1, the telling and pass 1 place 0"]


def test_R15_stop_alba_stands_while_she_speaks_when_a_new_pass_lands_with_her_question_moved_or_gone(room):
    # Found in the walk of run 11a: Stop Alba was drawn only on the tapped pass's place, and a pass that landed while
    # she spoke took it away. The state now says where her question stands in the panel shown now, or None.
    r = room()
    c, _ = attach(r)
    ready(c)
    c.alba.ask(PAGE, {"type": "ask", "pass": 1, "place": 3})
    assert c.page_state()["alba"]["speaking"]["place_now"] == 3
    show(c, 2, ["A new question?"] + QUESTIONS)                      # moved one down, its words the same
    speaking = c.page_state()["alba"]["speaking"]
    assert (speaking["pass"], speaking["place"], speaking["place_now"], speaking["speaking"]) == (1, 3, 4, True)
    show(c, 3, ["A new question?"])                                   # gone from the panel shown now
    assert c.page_state()["alba"]["speaking"]["place_now"] is None and c.page_state()["alba"]["speaking"]["speaking"]


def test_ruling_12_a_second_tap_asks_straight_away_and_a_cut_telling_is_said_again(room):
    r = room()
    c, voice = attach(r)
    ready(c)
    first = c.alba.ask(PAGE, {"type": "ask", "pass": 1, "place": 0})
    c.alba.page_said(PAGE, {"type": "alba", "event": "stopped", "span": 1, "at_s": 1.0, "held": 0})
    for _ in range(4):
        c.sound(PIECE)                                      # the tail passes
    assert c.alba.told is False and c.alba.open is None
    again = c.alba.ask(PAGE, {"type": "ask", "pass": 1, "place": 0})
    assert again.header["telling_s"] is not None and voice.spoken[-2:] == [words.TELLING, QUESTIONS[0]]   # told again (4.17)
    c.alba.page_said(PAGE, {"type": "alba", "event": "ended", "span": 2, "held": 0})
    for _ in range(4):
        c.sound(PIECE)
    assert c.alba.told is True
    third = c.alba.ask(PAGE, {"type": "ask", "pass": 1, "place": 3})
    assert third.header["telling_s"] is None and voice.spoken[-1] == QUESTIONS[3] and words.TELLING not in voice.spoken[-1:]
    assert first.header["span"] == 1


def test_R14_R28_a_question_spoken_to_its_end_is_shown_asked_and_one_cut_stays_offered(room):
    r = room()
    c, voice = attach(r)
    ready(c)
    c.alba.ask(PAGE, {"type": "ask", "pass": 1, "place": 0})
    c.alba.page_said(PAGE, {"type": "alba", "event": "ended", "span": 1, "held": 0})
    for _ in range(4):
        c.sound(PIECE)
    c.alba.ask(PAGE, {"type": "ask", "pass": 1, "place": 3})
    rows = c.alba.said.of(c.id)
    c.alba.page_said(PAGE, {"type": "alba", "event": "stopped", "span": 2, "held": 0, "at_s": 0.1})
    for _ in range(4):
        c.sound(PIECE)
    state = c.page_state()["alba"]
    assert [(q["fit"], q["asked"]) for q in state["questions"]] == [(True, True), (False, False), (False, False), (True, False)]
    assert c.alba.said.of(c.id)[-1]["cut_s"] == 0.1 and len(rows) == 3
    # The same words on a later panel are asked too: by their words, not by their place (R28).
    show(c, 2, ["Does the pain spread to your arm?", "Where exactly is the pain?"])
    assert [q["asked"] for q in c.page_state()["alba"]["questions"]] == [False, True]
    refused = c.alba.ask(PAGE, {"type": "ask", "pass": 2, "place": 1})
    assert refused == Refused("asked_already", words.TAP_ASKED)


@pytest.mark.parametrize("message, reason, sentence", [
    ({"type": "ask", "pass": 1, "place": 0, "words": "Say something else?"}, "words_sent", words.TAP_GONE),
    ({"type": "ask", "pass": 9, "place": 0}, "no_such_question", words.TAP_GONE),
    ({"type": "ask", "pass": 1, "place": 7}, "no_such_question", words.TAP_GONE),
    ({"type": "ask", "pass": "x", "place": 0}, "no_such_question", words.TAP_GONE),
    ({"type": "ask", "pass": 1, "place": 1}, "not_fit one_sentence", words.TAP_NOT_FIT),
    ({"type": "ask", "pass": 1, "place": 2}, "not_fit diagnosis", words.TAP_NOT_FIT),
])
def test_4_19_R7_the_page_sends_no_words_and_anything_else_is_refused_said_and_audited_with_no_word(room, message, reason, sentence):
    r = room()
    c, voice = attach(r)
    ready(c)
    assert c.alba.ask(PAGE, message) == Refused(reason, sentence) and voice.spoken == []
    details = audit_details(r, "alba.refused")
    assert details == [f"consultation {c.id}: {reason}"]
    assert not any(word in details[0].lower() for word in ("pain", "reflux", "angina", "something"))


def test_R15_each_reason_a_tap_is_off_in_its_order(room):
    r = room()
    not_installed = MadeVoice()
    not_installed.installed = False
    c, _ = attach(r, voice=not_installed)
    assert c.alba.off_reason() == words.TAP_NOT_INSTALLED
    c.alba.voice = MadeVoice()
    c.alba.voice_on = False
    assert c.alba.off_reason() == words.TAP_OFF_AT_START            # switched on later: off until the next consultation
    c.alba.voice_on = True
    c.alba.check = None
    assert c.alba.off_reason() == words.TAP_NO_CHECK
    c.alba.check = CHECK
    assert c.alba.off_reason() == words.TAP_NO_MICROPHONE
    ready(c, devices=False)
    assert c.alba.off_reason() == words.TAP_NO_MICROPHONE
    c.alba.devices_from("Another speaker", CHECK["microphone"])
    assert c.alba.off_reason() == words.TAP_DEVICE_CHANGED
    c.alba.devices_from(CHECK["speaker"], CHECK["microphone"])
    assert c.alba.off_reason() is None
    c.alba.ask(PAGE, {"type": "ask", "pass": 1, "place": 0})
    assert c.alba.off_reason() == words.TAP_SPEAKING                # one thing at a time (ruling 5)
    assert c.alba.ask(OTHER, {"type": "ask", "pass": 1, "place": 3}) == Refused("off", words.TAP_SPEAKING)
    c.alba.voice.state, c.alba.voice.reason = "failed", "made: it died"
    assert c.alba.off_reason() == words.VOICE_STOPPED.format(reason="made: it died")


def test_10_4_a_voice_that_fails_is_a_refusal_with_its_reason_and_no_span(room):
    r = room()
    c, voice = attach(r, voice=MadeVoice(fail=True))
    ready(c)
    refused = c.alba.ask(PAGE, {"type": "ask", "pass": 1, "place": 0})
    assert isinstance(refused, Refused) and refused.reason == "worker_failed" and c.silence.span is None
    assert c.alba.said.of(c.id) == [] and c.alba.off_reason().startswith(words.VOICE_STOPPED.split("{")[0])


def test_ruling_9_stop_alba_on_another_page_is_passed_to_the_page_that_plays_and_the_cut_is_written(room):
    r = room()
    c, _ = attach(r)
    ready(c)
    c.alba.ask(PAGE, {"type": "ask", "pass": 1, "place": 0})
    c.alba.page_said(OTHER, {"type": "alba", "event": "ended", "span": 1, "held": 0})       # another page cannot end it
    assert c.alba.open.speaking
    c.alba.stop_pressed(OTHER)
    assert c.page_state()["alba"]["speaking"]["stop_asked"] is True
    c.alba.page_said(PAGE, {"type": "alba", "event": "stopped", "span": 1, "held": 0, "at_s": 1.0})
    rows = c.alba.said.of(c.id)
    assert [(row["how"], row["cut_s"], row["told"]) for row in rows] == [("stopped", 1.0, 0), ("stopped", None, None)]
    assert audit_details(r, "alba.ended") == [f"consultation {c.id}: span 1, stopped"]


def test_ruling_4_the_page_going_ends_her_speaking_and_the_tail_is_counted_in_the_next_page_s_samples(room):
    r = room()
    c, _ = attach(r)
    ready(c)
    c.alba.ask(PAGE, {"type": "ask", "pass": 1, "place": 3})
    c.alba.page_gone(OTHER)
    assert c.alba.open.speaking                                       # not the page that plays it
    c.alba.page_gone(PAGE)
    assert c.alba.said.of(c.id)[-1]["how"] == "page_gone" and c.alba.open is not None
    for _ in range(3):
        c.sound(PIECE)                                                # a page loaded again: the tail passes in its pieces
    assert c.alba.open is None and c.alba.said.of(c.id)[-1]["silence_to_s"] == pytest.approx(0.5)


def test_ruling_4_a_page_that_never_says_ends_the_span_by_itself_and_stop_closes_an_open_span(room):
    r = room()
    c, _ = attach(r)
    ready(c)
    c.alba.ask(PAGE, {"type": "ask", "pass": 1, "place": 3})
    for _ in range(40):
        c.sound(PIECE)
    rows = c.alba.said.of(c.id)
    assert rows[-1]["how"] == "by_itself" and c.alba.open is None and c.alba.told is False
    c.alba.ask(PAGE, {"type": "ask", "pass": 1, "place": 0})
    c.stop()
    last = c.alba.said.of(c.id)[-1]
    assert last["how"] == "consultation_stopped" and last["silence_to_s"] == pytest.approx(10.0) and c.alba.open is None


def test_ruling_4_a_tap_after_stop_is_refused(room):
    r = room()
    c, _ = attach(r)
    ready(c)
    c.stop()
    assert isinstance(c.alba.ask(PAGE, {"type": "ask", "pass": 1, "place": 0}), Refused)
