"""The first proof of R6 (spec 15.15, ruling 4; R6, R27; V1_LESSONS 1.1,
1.2, 4.2, 4.3 and 4.5): while Alba speaks, every piece of the page's sound
is silence at the one place where it enters the consultation, so no sample
of her span or its tail reaches the recording, the loudness or the speech
door; the silence is counted in samples and cut at the sample; a piece
wholly before her span is untouched; a page that never says the end, a
Stop Alba, a failed playing and a span open at Stop each end it. A made
page and a made speech worker: no voice, no sound card."""

from __future__ import annotations

import wave
from array import array

import pytest

from openconsult.alba.silence import ALLOWANCE_S, TAIL_CEILING_S, TAIL_FLOOR_S, Silence, tail_of
from tests.test_live import CAPTURE, RATE, room  # noqa: F401 - the fixture
from tests.test_loudness import square

PIECE = square(0.25, rate=RATE)               # 12,000 samples of a loud tone, never zero
N = len(PIECE) // 2


def samples(pcm: bytes) -> array:
    found = array("h")
    found.frombytes(pcm)
    return found


def zeros_at(pcm: bytes) -> list[int]:
    return [i for i, s in enumerate(samples(pcm)) if s == 0]


def test_ruling_4_a_piece_wholly_before_the_span_is_untouched_and_the_span_starts_at_the_next_sample():
    silence = Silence(RATE)
    assert silence.apply(PIECE) == PIECE
    assert silence.begin(1, sound_s=1.0, tail_s=0.3) == N
    assert samples(silence.apply(PIECE)) == array("h", [0] * N)         # from the hand-over on: all silence
    with pytest.raises(RuntimeError):
        silence.begin(2, 1.0, 0.3)                                       # one span at a time


def test_ruling_4_the_tail_is_counted_in_samples_and_cut_at_the_sample():
    silence = Silence(RATE)
    silence.apply(PIECE)
    silence.begin(1, sound_s=1.0, tail_s=0.3)
    silence.apply(PIECE)
    end = silence.end_speaking(held=1000)                                 # the page still held 1,000 samples back
    assert end == 2 * N + 1000 + round(0.3 * RATE)
    out = b"".join(silence.apply(PIECE) for _ in range(2))
    kept = samples(out)
    cut = end - 2 * N                                                     # the tail's last sample, inside the 4th piece
    assert all(s == 0 for s in kept[:cut]) and kept[cut:] == samples(PIECE + PIECE)[cut:]
    assert [(c.n, c.start, c.silence_to, c.by_itself) for c in silence.take_closed()] == [(1, N, end, False)]
    assert silence.apply(PIECE) == PIECE and silence.silenced == end - N


def test_ruling_4_a_page_that_never_says_the_end_ends_the_span_by_itself_after_the_sound_the_allowance_and_the_tail():
    silence = Silence(RATE)
    silence.begin(1, sound_s=2.0, tail_s=0.5)
    limit = round((2.0 + ALLOWANCE_S) * RATE) + round(0.5 * RATE)
    out = b"".join(silence.apply(PIECE) for _ in range(20))               # five seconds, no word from the page
    assert zeros_at(out) == list(range(limit)) and silence.span is None
    assert [(c.silence_to, c.by_itself) for c in silence.take_closed()] == [(limit, True)]
    assert silence.end_speaking() is None                                 # a late word changes nothing


def test_ruling_4_the_tail_used_is_the_check_s_figure_held_at_the_floor_and_the_two_drafts_stand():
    assert (TAIL_FLOOR_S, TAIL_CEILING_S, ALLOWANCE_S) == (0.3, 1.5, 2.0)
    assert tail_of(None) == 0.3 and tail_of(0.1) == 0.3 and tail_of(0.8) == 0.8


def recorded(path) -> bytes:
    with wave.open(str(path)) as w:
        return w.readframes(w.getnframes())


def door_bytes(worker) -> bytes:
    return b"".join(payload for header, payload in worker.requested("audio"))


@pytest.mark.parametrize("ending", ["ended", "stopped", "failed", "never", "at_stop"])
def test_R6_proof_one_no_sample_of_her_span_or_its_tail_reaches_the_recording_the_loudness_or_the_door(room, tmp_path, ending):
    r = room()
    c = r.consultation
    c.begin_sound(CAPTURE)
    for _ in range(4):
        c.sound(PIECE)                                                    # one second of the patient before her
    began = c.begin_span(1, sound_s=1.0, tail_s=0.4)
    assert began == 1.0
    for _ in range(2):
        c.sound(PIECE)                                                    # her half second... and the page's word comes
    if ending in ("ended", "stopped", "failed"):
        end = c.end_speaking(held=0)
        assert end == pytest.approx(1.5 + 0.4)
    else:
        end = 1.0 + 1.0 + ALLOWANCE_S + 0.4 if ending == "never" else 1.5
    for _ in range(4 if ending != "never" else 16):
        if ending == "at_stop":
            break
        c.sound(PIECE)
    if ending == "at_stop":
        c.stop()
        c.wait_for_pass()
    total = samples(recorded(tmp_path / "data" / "recordings" / f"consultation_{c.id}.wav"))
    a, b = round(began * RATE), round(end * RATE)
    assert all(s == 0 for s in total[a:b])                               # the recording: silence over the span and its tail
    assert total[:a] == samples(PIECE * 4)                                # before: untouched
    assert all(s != 0 for s in total[b:b + 10]) or ending == "at_stop"    # after: the room again, from the very sample
    sent = samples(door_bytes(r.worker))
    assert all(s == 0 for s in sent[a:b]) and sent[:a] == samples(PIECE * 4)     # the door: the same
    window = c.loudness.window
    assert all(level == float("-inf") for level in c.loudness.windows[-(-a // window):b // window])   # the loudness: silence
    assert c.silence.span is None and c.silence.silenced == b - a


def test_R6_pieces_held_back_while_speech_starts_pass_the_place_first(room, tmp_path):
    r = room()
    c = r.consultation
    c.begin_sound(CAPTURE)
    c.speech.state = "starting"                                           # the door not open yet: pieces are kept in hand
    c.begin_span(1, 1.0, 0.3)
    c.sound(PIECE)
    assert c._pending and all(s == 0 for s in samples(c._pending[-1]))   # kept in hand already silent
