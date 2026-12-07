"""The measurement of the answer lost after Alba's first question (spec
15.15; the details of run 11b, mend two): one silence of a given length
ending a given time before the patient's onset, in a cut that is the same
for every length, through the app's own Silence; and its counts from the
stored results alone. Made sound and made results only: no voice, no model."""

from __future__ import annotations

import json
import wave
from array import array

import pytest

from openconsult.bench import alba_commands
from openconsult.bench.cli import main
from openconsult.bench.speech import alba_gap, alba_wire
from openconsult.bench.speech.reference import build
from tests.test_alba_bench import SCRIPT, line, made_result

RATE = 16000


def test_mend_two_her_voice_fills_the_silence_whole_then_cut_and_the_cut_is_the_same_for_every_silence():
    assert list(alba_gap.fill(array("h", [1, 2, 3]), 7)) == [1, 2, 3, 1, 2, 3, 1]
    assert list(alba_gap.fill(array("h", [1, 2, 3]), 2)) == [1, 2]
    pcm = array("h", range(100)) * (RATE * 100 // 100)                     # 100 s of a made room
    piece, from_s, to_s = alba_gap.cut_of(pcm.tobytes(), RATE, 60.0)
    assert (from_s, to_s) == (pytest.approx(60.0 - alba_gap.CUT_BEFORE_S), pytest.approx(80.0))
    assert len(piece) == 2 * round((alba_gap.CUT_BEFORE_S + alba_gap.CUT_AFTER_S) * RATE)
    # The hand-over falls on a piece's boundary; the silence is the one asked for to within half a piece.
    for silence_s in (2.0, 4.0, 8.0, 12.0, 16.0, 24.0):
        for after_s in (0.6, 2.0):
            hand = alba_gap.hand_of(alba_gap.CUT_BEFORE_S, after_s, silence_s)
            assert (hand / 0.25) == round(hand / 0.25)
            assert abs((alba_gap.CUT_BEFORE_S - after_s - hand) - silence_s) <= 0.125


def test_mend_two_R6_the_one_silence_ends_after_s_before_the_onset_to_the_sample_every_sample_zero_over_it():
    room = array("h", [1000] * (RATE * 40))                                # a loud made room, never zero
    onset, after, tail = 30.0, 0.6, 0.3
    hand, to = alba_gap.hand_of(onset, after, 4.0), onset - after
    assert hand == 25.5
    her = alba_gap.fill(array("h", [4000] * RATE), round((to - tail - hand - alba_wire.MADE_DELAY_S) * RATE))
    mic = alba_wire.mixed(room, RATE, [hand], her)
    pcm, spans = alba_gap.gap_silenced(mic, RATE, hand, to, tail)
    assert spans == [{"n": 1, "handed_s": 25.5, "ended_s": pytest.approx(29.1), "silence_to_s": pytest.approx(29.4),
                      "by_itself": False}]
    out = array("h")
    out.frombytes(pcm)
    assert all(s == 0 for s in out[round(25.5 * RATE):round(29.4 * RATE)])
    assert out[round(25.5 * RATE) - 1] == 1000 and out[round(29.4 * RATE)] != 0
    assert alba_wire.not_zero(pcm, RATE, spans) == [0]


def test_mend_two_her_counting_voice_is_read_from_its_kept_file_and_no_voice_is_started(tmp_path):
    her = tmp_path / "kept" / "her-counting.wav"
    her.parent.mkdir()
    with wave.open(str(her), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(RATE)
        out.writeframes(array("h", [7] * 160).tobytes())
    her.with_suffix(".json").write_text(json.dumps({"numbers": [{"word": "one"}], "voice": {"piper": "made"}}))
    said = []
    kept = alba_commands._counting_kept(her, tmp_path / "no-voice-here", RATE, said.append)
    assert kept is not None and list(kept[0]) == [7] * 160 and kept[1] == [{"word": "one"}] and said == []
    # With no kept file and no voice installed, it stops and says why; nothing is made.
    assert alba_commands._counting_kept(tmp_path / "none.wav", tmp_path / "no-voice-here", RATE, said.append) is None
    assert said and said[0].startswith("STOP: Alba's voice is not installed")


def _with(lines, to_s=8.0):
    found = made_result(lines, [{"n": 1, "handed_s": to_s - 1.5, "ended_s": to_s - 0.3, "silence_to_s": to_s}])
    found["alba"].update(silence_s=1.5, after_s=0.6)
    return found


def test_mend_two_the_counts_the_first_six_seconds_lost_the_first_line_the_made_lines_and_the_marks_of_R6():
    reference = build(SCRIPT)
    first = [line(0.0, 2.0, "Tell me about the pain."), line(2.0, 6.0, "It started one week ago and it is worse at night."),
             line(6.0, 7.0, "Anything else?")]
    without = made_result(first + [line(8.0, 12.0, "My jaw hurts when I chew and my head is tender.")])
    # Her silence ends at 8.0 s; the patient's eleven words from 8.0 s fall in the first six seconds. With her, the
    # line begins only at 10.0 s and its first six words are lost, live and at Stop alike.
    counts = alba_gap.score_gap(without, _with(first + [line(10.0, 12.0, "and my head is tender.")]), reference)
    for name in ("live", "stop"):
        assert (counts[f"{name}_window_words"], counts[f"{name}_window_lost"]) == (11, 6)
        assert counts[f"{name}_first_line_after_s"] == 2.0 and counts[f"{name}_first_line_after_s_without"] == 0.0
        assert counts[f"{name}_made_lines"] == 0
    assert counts["silence_s"] == 1.5 and counts["after_s"] == 0.6 and counts["not_zero"] == 0
    assert counts["r6"] == {"no number word in a span": True, "no more number words than without her": True,
                            "every sample over a span zero": True}
    # A line that holds no word of the script is counted as made; a number word of hers in a span fails R6.
    counts = alba_gap.score_gap(without, _with(first + [line(7.0, 7.4, "seven"), line(8.0, 12.0, without["stop"]["lines"][-1]["text"])]),
                                reference)
    assert counts["stop_window_lost"] == 0 and counts["stop_made_lines"] == 1
    assert not counts["r6"]["no number word in a span"] and not counts["r6"]["no more number words than without her"]


def test_mend_two_the_bench_command_line_names_the_gap_mode_and_its_score(capsys):
    with pytest.raises(SystemExit):
        main(["alba-wire", "--help"])
    shown = capsys.readouterr().out
    assert all(flag in shown for flag in ("--cut", "--first-silence", "--onset-after", "--her"))
    with pytest.raises(SystemExit):
        main(["alba-wire-score", "--help"])
    assert "--gap" in capsys.readouterr().out
    assert alba_commands.GAP_NAME.match("s14-gap12.0-after0.6").groupdict() == {"recording": "s14", "gap": "12.0", "after": "0.6"}
