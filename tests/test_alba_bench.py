"""The bench of Alba (spec 15.15, rulings 4 and 5; R6; V1_LESSONS 1.2; the
details of run 11a and the review of its plan, points 2, 4 and 5): the
counting voice's numbers at known samples; her sound mixed in with the
made delay and tail; the app's own Silence over each span, every sample
zero from the hand-over to the tail's end; the marks of the second proof
scored on made results, the patient's words counted under a span, in a
tail and outside both; the count of questions fit to speak on a made
calls file, read only. No speech choice, no voice, no model: made parts."""

from __future__ import annotations

import json
import sqlite3
from array import array

import pytest

from openconsult.alba.fit import ADVISES, DIAGNOSIS, ONE_SENTENCE, QUESTION
from openconsult.bench import alba_fit
from openconsult.bench.cli import main
from openconsult.bench.speech import alba_wire
from openconsult.bench.speech.reference import build
from tests.alba_made import MadeVoice

RATE = 16000


def test_V1_LESSONS_1_2_her_numbers_one_to_ten_each_made_by_itself_at_a_known_sample():
    voice = MadeVoice()
    her, numbers = alba_wire.counting_voice(voice.speak, RATE)
    assert voice.spoken == ["One.", "Two.", "Three.", "Four.", "Five.", "Six.", "Seven.", "Eight.", "Nine.", "Ten."]
    # Each made number is 0.1 s at 22050, resampled to 1600 samples, then 0.2 s of silence.
    assert [n["word"] for n in numbers] == list(alba_wire.COUNT_WORDS)
    assert numbers[0] == {"word": "one", "start_s": 0.0, "end_s": 0.1} and numbers[1]["start_s"] == pytest.approx(0.3)
    assert len(her) == 10 * (1600 + round(alba_wire.NUMBER_GAP_S * RATE))
    ramp = array("h", [0, 100, 200, 300])
    assert list(alba_wire.resample(ramp.tobytes(), 4, 8)) == [0, 50, 100, 150, 200, 250, 300, 300]


def test_ruling_4_R6_her_sound_mixed_in_then_silenced_by_the_app_s_own_silence_every_sample_zero_over_each_span():
    recording = array("h", [1000] * (RATE * 20))          # a loud made room, never zero
    her = array("h", [4000] * (RATE * 2))                  # 2 s of her
    mic = alba_wire.mixed(recording, RATE, [5.0], her)
    delay = round(alba_wire.MADE_DELAY_S * RATE)
    assert mic[5 * RATE + delay - 1] == 1000 and mic[5 * RATE + delay] > 1000          # she arrives after the made delay
    tail_start = 5 * RATE + delay + len(her)
    assert mic[tail_start] > mic[tail_start + round(0.4 * RATE)] > 1000 and mic[tail_start + round(0.5 * RATE)] == 1000
    pcm, spans = alba_wire.silenced(mic, RATE, [5.0], 2.0, 0.3)
    assert spans == [{"n": 1, "handed_s": 5.0, "ended_s": 7.0, "silence_to_s": 7.3, "by_itself": False}]
    out = array("h")
    out.frombytes(pcm)
    assert all(s == 0 for s in out[5 * RATE:round(7.3 * RATE)]) and out[5 * RATE - 1] == 1000 and out[round(7.3 * RATE)] != 0
    assert alba_wire.not_zero(pcm, RATE, spans) == [0]
    # With a made tail longer than the silence's tail, her hang reaches past it: the proof's whole-transcript mark is there for it.
    assert out[round(7.3 * RATE)] > 1000


SCRIPT = ("**DOCTOR:** Tell me about the pain.\n**PATIENT:** It started one week ago and it is worse at night.\n"
          "**DOCTOR:** Anything else?\n**PATIENT:** My jaw hurts when I chew and my head is tender.\n")


def made_result(lines, spans=None):
    found = {"pieces": [{"lines": lines}], "failure": None,
             "stop": {"lines": lines, "last_live": [], "raw": [], "refused": []}}
    if spans is not None:
        found["alba"] = {"tail_s": 0.3, "spans": spans, "not_zero": [0] * len(spans)}
    return found


def line(start, end, text):
    return {"start": start, "end": end, "text": text, "speaker": None}


def test_review_point_4_the_marks_count_the_patient_s_words_under_a_span_in_a_tail_and_outside_both():
    reference = build(SCRIPT)
    without = made_result([line(0.0, 2.0, "Tell me about the pain."), line(2.0, 6.0, "It started one week ago and it is worse at night."),
                           line(6.0, 7.0, "Anything else?"), line(8.0, 12.0, "My jaw hurts when I chew and my head is tender.")])
    # The patient's first line holds 11 words over 4 s, each at the middle of its eleventh: "week ago and it is" fall
    # under her span from 3.0 s to 5.0 s (lost by design), "worse at" in its tail to 5.6 s; outside both, "one" and the
    # second line's "is" are lost.
    spans = [{"n": 1, "handed_s": 3.0, "ended_s": 5.0, "silence_to_s": 5.6}]
    with_alba = made_result([line(0.0, 2.0, "Tell me about the pain."), line(2.0, 3.0, "It started"),
                             line(5.6, 6.0, "night."), line(6.0, 7.0, "Anything else?"),
                             line(8.0, 12.0, "My jaw hurts when I chew and my head tender.")], spans)
    marks = alba_wire.score(without, with_alba, reference)
    assert (marks["patient_under"], marks["patient_under_lost"]) == (5, 5)
    assert (marks["patient_tail"], marks["patient_tail_lost"], marks["patient_tail_lost_share"]) == (2, 2, 1.0)
    assert (marks["patient_outside"], marks["patient_outside_lost"], marks["patient_outside_lost_share"]) == (15, 2, round(2 / 15, 4))
    assert marks["stop_number_words_in_spans"] == 0 and marks["stop_number_words_with"] == 0 and marks["stop_number_words_without"] == 1
    assert marks["passed"] == {"no number word in a span": True, "no more number words than without her": True,
                               "every sample over a span zero": True,
                               "the patient's words outside spans and tails lost at most 2 %": False}
    # A number word of hers in a line within a span fails, and so does one more than without her anywhere.
    leaked = made_result(with_alba["stop"]["lines"] + [line(4.0, 4.5, "seven"), line(5.7, 5.9, "ten")], spans)
    marks = alba_wire.score(without, leaked, reference)
    assert marks["stop_number_words_in_spans"] == 1 and not marks["passed"]["no number word in a span"]
    assert not marks["passed"]["no more number words than without her"]


def test_R6_a_number_word_in_a_span_goes_by_its_own_time_where_the_choice_gives_words_their_times():
    """Mail 2 of run 11a, point 6: a long line whose middle falls in a span no longer counts its number word as in the
    span when the word's own time is outside it; a word with no time goes by its segment's; both counts are kept."""
    reference = build(SCRIPT)
    without = made_result([line(0.0, 2.0, "Tell me about the pain.")])
    spans = [{"n": 1, "handed_s": 3.0, "ended_s": 5.0, "silence_to_s": 5.6}]
    with_alba = made_result([line(0.0, 8.0, "There was one odd moment.")], spans)
    with_alba["pieces"] = [{"lines": [line(0.0, 1.0, "There was one"), line(6.0, 6.6, "odd moment.")]}]     # live, by line
    with_alba["stop"]["raw"] = [{"start": 0.0, "end": 8.0, "text": "There was one odd moment.",
                                 "words": [{"word": "There", "start": 0.1, "end": 0.3}, {"word": "was", "start": 0.3, "end": 0.5},
                                           {"word": "one", "start": 0.6, "end": 0.9}, {"word": "odd", "start": 6.0, "end": 6.2},
                                           {"word": "moment.", "start": 6.2, "end": 6.6}]}]
    marks = alba_wire.score(without, with_alba, reference)
    assert marks["stop_by_word_time"] is True
    assert (marks["stop_number_words_in_spans"], marks["stop_number_words_in_spans_by_line"]) == (0, 1)
    assert marks["passed"]["no number word in a span"] is True
    # A number word the choice gave no time goes by its segment's, here inside the span.
    with_alba["stop"]["raw"] = [{"start": 3.5, "end": 4.5, "text": "ten", "words": [{"word": "ten"}]},
                                {"start": 0.0, "end": 1.0, "text": "There", "words": [{"word": "There", "start": 0.1, "end": 0.3}]}]
    marks = alba_wire.score(without, with_alba, reference)
    assert marks["stop_number_words_in_spans"] == 1 and not marks["passed"]["no number word in a span"]
    # A choice that gives no word its time (Nemotron's stored result) is scored by the line, as before.
    with_alba["stop"]["raw"] = []
    marks = alba_wire.score(without, with_alba, reference)
    assert marks["stop_by_word_time"] is False and marks["stop_number_words_in_spans"] == 1


def test_ruling_5_the_count_of_questions_fit_to_speak_by_distinct_question_and_by_rule_and_phrase(tmp_path):
    db = tmp_path / "calls.db"
    connection = sqlite3.connect(db)
    connection.execute("CREATE TABLE model_call (id INTEGER PRIMARY KEY, job TEXT, reply TEXT)")
    first = {"differentials": [{"condition": "Giant cell arteritis"}],
             "questions_to_ask": ["Does your jaw hurt when you chew?", "Is it giant cell arteritis, do you think?",
                                  "You should rest. Any fever?", "Any change in your vision"]}
    again = {"differentials": [], "questions_to_ask": ["Does your jaw hurt when you chew?", "It is likely a migraine, is it not?"]}
    for k, reply in enumerate((first, again)):
        # Two engines' shapes: the bare answer, and Ollama's message.
        raw = json.dumps(reply) if k == 0 else json.dumps({"message": {"content": json.dumps(reply)}})
        connection.execute("INSERT INTO model_call (job, reply) VALUES ('assessment', ?)", (raw,))
    connection.execute("INSERT INTO model_call (job, reply) VALUES ('alarm', '{}')")
    connection.commit()
    connection.close()
    before = db.read_bytes()
    counted = alba_fit.count(alba_fit.replies_of(db))
    assert db.read_bytes() == before                                         # read only
    assert (counted["replies"], counted["questions"], counted["distinct"], counted["fit"]) == (2, 6, 5, 1)
    assert counted["by_rule"] == {ONE_SENTENCE: 1, QUESTION: 1, ADVISES: 1, DIAGNOSIS: 1}
    assert counted["by_phrase"]["likely"] == 1 and sum(counted["by_phrase"].values()) == 1
    assert counted["examples"]["fit"] == ["Does your jaw hurt when you chew?"]


def test_the_bench_command_line_names_alba_s_three_commands_and_refuses_a_tail_with_no_spans(tmp_path, capsys):
    with pytest.raises(SystemExit):
        main(["alba-wire", "--recordings", str(tmp_path), "--recording", "s1", "--arm", "nemotron", "--data-folder", str(tmp_path),
              "--out", str(tmp_path / "out")])                                # neither --without nor --tail
    assert "one of the arguments --without --tail is required" in capsys.readouterr().err
    for name in ("alba-wire-score", "alba-fit"):
        with pytest.raises(SystemExit) as shown:
            main([name, "--help"])
        assert shown.value.code == 0
