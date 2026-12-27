"""Alba's words on the pages (spec 15.15, ruling 4; R4, R6; the details
of run 11a, Her words on the pages): they stand at their place by time, as
hers, in a look of their own, with no line number, no line id, no marked
part and no control, on the live page and in both views of the review
page; the count of lines is the same with her or without her; no note,
no check of who spoke and no model call reads her words; the player
marks her silence. A made voice, a made engine, made sound."""

from __future__ import annotations

import json
import re

import pytest

from openconsult.alba import pages, words as alba_words
from openconsult.alba.said import BY_ITSELF, CONSULTATION_STOPPED, FAILED, PAGE_GONE, QUESTION, STOPPED, TELLING
from openconsult.consult.live import FINAL
from tests.alba_made import CHECK, QUESTIONS, MadeVoice, show
from tests.conftest import log_in, set_up
from tests.fakes import MadeUpWorker
from tests.test_loudness import square
from tests.test_review_page import CAPTURE, LINES, RATE, app_on, engine_with, nemotron_doors
from tests.test_row_keep import stop_thread_done
from tests.test_start import PATIENT, TICKS
from tests.test_stop import until

PIECE = square(0.25, rate=RATE)
PAGE = object()


def row(n, span, kind, words, began, offset=0.0, how="ended", cut=None, silence_to=None, told=None, failure=None):
    return {"n": n, "span": span, "kind": kind, "words": words, "began_s": began, "offset_s": offset, "how": how, "cut_s": cut,
            "silence_to_s": silence_to, "ended_s": began + 1.0, "told": told, "failure": failure}


def test_ruling_4_her_rows_as_the_pages_show_them_placed_by_time_and_marked_on_the_player():
    rows = [row(1, 1, TELLING, "Hello.", 0.55, silence_to=3.0), row(2, 1, QUESTION, "Where?", 0.55, offset=1.2, silence_to=3.0),
            row(3, 2, QUESTION, "When?", 9.0, how=STOPPED, cut=0.4, silence_to=10.0)]
    entries = pages.entries_of(rows)
    assert [(e["label"], e["words"], e["began_s"], e["mark"]) for e in entries] == [
        (alba_words.ALBA_SAID, "Hello.", 0.55, None), (alba_words.ALBA_ASKED, "Where?", 1.75, None),
        (alba_words.ALBA_ASKED, "When?", 9.0, alba_words.STOPPED_BY_YOU)]
    turns = [{"number": 1, "lines": [{"start_s": 0.0}]}, {"number": 2, "lines": [{"start_s": 0.6}]}, {"number": 3, "lines": [{"start_s": 5.0}]}]
    before, after = pages.placed(entries, turns)
    assert {k: [e["words"] for e in v] for k, v in before.items()} == {2: ["Hello."], 3: ["Where?"]} and [e["words"] for e in after] == ["When?"]
    assert pages.player_spans(rows) == [
        {"start_s": 0.55, "end_s": 3.0, "title": f"{alba_words.ALBA_SAID}: Hello. {alba_words.ALBA_ASKED}: Where?"},
        {"start_s": 9.0, "end_s": 10.0, "title": f"{alba_words.ALBA_ASKED}: When?"}]


@pytest.mark.parametrize("how, kind, cut, told, failure, mark", [
    ("ended", QUESTION, None, None, None, None),
    (None, QUESTION, None, None, None, None),                                          # speaking still
    (STOPPED, QUESTION, 0.4, None, None, alba_words.STOPPED_BY_YOU),
    (STOPPED, QUESTION, None, None, None, alba_words.NOT_REACHED),                     # stopped in the telling: never said
    (STOPPED, TELLING, None, 1, None, None),                                           # the telling played whole, then stopped
    (FAILED, QUESTION, None, None, "it could not begin within 1.5 s",
     alba_words.NOT_PLAYED.format(reason="it could not begin within 1.5 s")),
    (PAGE_GONE, QUESTION, None, None, None, alba_words.CUT_SHORT),
    (BY_ITSELF, TELLING, None, 0, None, alba_words.CUT_SHORT),
    (CONSULTATION_STOPPED, QUESTION, 0.2, None, None, alba_words.CUT_SHORT),
])
def test_R16_a_part_that_did_not_play_to_its_end_is_never_shown_as_plainly_said(how, kind, cut, told, failure, mark):
    # Found in the walk of run 11a: a question whose playing failed before it began stood on the review page as asked.
    assert pages.mark_of(row(1, 1, kind, "Where?", 1.0, how=how, cut=cut, told=told, failure=failure)) == mark


def with_alba(tmp_path, clock, machine):
    """A consultation through to its review page, with Alba asking one question between the two lines."""
    # The second line starts at 5 s, after her span of 0.25 s to about 3 s.
    worker = MadeUpWorker(live=[LINES[0], [], [], [], [], [{**LINES[1][0], "start": 5.0, "end": 5.5}]])
    app, client = app_on(tmp_path, clock, machine, nemotron_doors(worker), engine_with())
    p = app.state.parts
    p.voice = MadeVoice()
    p.stored.set_alba_voice(True)
    p.alba_checks.add(speaker=CHECK["speaker"], microphone=CHECK["microphone"], heard=1, tail_s=0.3, answer="yes", passed=True)
    set_up(client)
    log_in(client)
    client.post("/patients", data=PATIENT)
    client.post("/consultations/start/1", data=TICKS)
    c = p.running[1]
    from openconsult.web.live import capture_from
    c.begin_sound(capture_from(CAPTURE))
    c.alba.devices_from(CHECK["speaker"], CHECK["microphone"])
    c.sound(PIECE)
    c.wait_for_pass()
    show(c, 1, QUESTIONS)
    c.alba.ask(PAGE, {"type": "ask", "pass": 1, "place": 0})
    live = c.page_state()
    for _ in range(3):
        c.sound(PIECE)
    c.alba.page_said(PAGE, {"type": "alba", "event": "ended", "span": 1, "held": 0})
    for _ in range(4):
        c.sound(PIECE)
        c.wait_for_pass()
    client.post("/consultations/1/stop")
    assert until(lambda: c.stop_stage == "who_spoke")
    client.post("/consultations/1/speakers", data={"speaker": "S1"})
    assert until(lambda: c.state == FINAL)
    return app, client, c, live


def test_R6_her_words_stand_at_their_place_on_both_views_of_the_review_page_and_are_never_a_line(tmp_path, clock, machine):
    app, client, c, live = with_alba(tmp_path, clock, machine)
    p = app.state.parts
    lines = p.consultations.transcript_lines(1)
    assert len(lines) == 2 and not any(alba_words.TELLING in ln["text"] or QUESTIONS[0] in ln["text"] for ln in lines)
    raw = client.get("/consultations/1").text
    said = re.findall(r'<p class="alba-said" data-alba="(\d+)">(.*?)</p>', raw, re.S)
    assert [n for n, _ in said] == ["1", "2", "1", "2"]                             # each, once in each view
    for _, inner in said:
        assert "<button" not in inner and "data-part" not in inner and 'id="line-' not in inner and "[" not in inner
    passages = raw.split('id="passages"')[1].split('id="final-transcript"')[0]
    assert passages.index('id="passage-1"') < passages.index('data-alba="1"') < passages.index('data-alba="2"') < passages.index('id="passage-2"')
    advanced = raw.split('id="final-transcript"')[1]
    assert advanced.index('id="turn-1"') < advanced.index('data-alba="1"') < advanced.index('id="turn-2"')
    assert raw.count('class="line') == raw.replace('class="alba-said"', "").count('class="line')     # the count of lines is hers-free
    # No model call read her words: the alarm, the assessment, the check of who spoke, the note (R6).
    sent = [r["request"] for r in p.db.query("SELECT request FROM model_call")]
    assert len(sent) >= 3 and not any(QUESTIONS[0] in s or "computer voice" in s for s in sent)
    # The note cites lines by number, and only a line of the transcript has a number.
    cited = [n for e in p.db.query("SELECT lines FROM note_entry") for n in json.loads(e["lines"])]
    assert cited and set(cited) <= {1, 2}
    # The player marks her silence.
    player = json.loads(raw.split('<script id="player-data" type="application/json">')[1].split("</script>")[0])
    rows = p.said.of(1)
    assert (rows[0]["began_s"], rows[0]["silence_to_s"]) == (0.25, 1.3)       # the hand-over; the page's end and the tail of 0.3 s
    assert [(s["start_s"], s["end_s"]) for s in player["alba"]] == [(0.25, 1.3)]
    assert QUESTIONS[0] in player["alba"][0]["title"]


def test_ruling_4_on_the_live_page_her_words_come_in_the_state_at_their_time_with_no_number(tmp_path, clock, machine):
    app, client, c, live = with_alba(tmp_path, clock, machine)
    said = live["alba"]["said"]
    assert [(e["label"], e["words"]) for e in said] == [(alba_words.ALBA_SAID, alba_words.TELLING), (alba_words.ALBA_ASKED, QUESTIONS[0])]
    assert all("n" in e and "line" not in e and "speaker" not in e for e in said)
    assert [ln["n"] for ln in live["transcript"]["lines"]] == [1]
    script = client.get("/static/panels.js").text
    assert "albaLine(" in script and "'alba-said'" in script


# The owner's room check of run 11a (mail 8): he spoke alone, so his opening and five answers stood as one block, and her
# sentence and five questions under it. One speaker with lines before, between and after two of her spans: L1 and L2
# before the first, L3 between, L4 and L5 after the second.
ALONE = [{"id": k, "start": start, "end": start + 0.4, "text": f"Answer {k}.", "speaker": "S1", "confidence": None}
         for k, start in ((1, 0.0), (2, 0.6), (3, 2.5), (4, 4.5), (5, 5.1))]
ALONE_CHECK = {"lines": [{"line": k, "label": "patient"} for k in range(1, 6)]}


def alone_lines():
    return [{"n": ln["id"], "start_s": ln["start"], "end_s": ln["end"], "text": ln["text"], "label": "patient"} for ln in ALONE]


def test_ruling_4_of_15_15_a_turn_of_one_speaker_is_broken_where_her_parts_fall_and_her_parts_stand_between():
    from openconsult.consult import reading
    from openconsult.web.review import turns_of
    lines = alone_lines()
    rows = [row(1, 1, TELLING, "Hello.", 1.2, silence_to=2.3), row(2, 1, QUESTION, "Where?", 1.2, offset=0.5, silence_to=2.3),
            row(3, 2, QUESTION, "When?", 3.5, silence_to=4.3)]
    times = [e["began_s"] for e in pages.entries_of(rows)]
    turns = turns_of(lines, times)
    assert [(t["number"], t["first"], t["last"], t["speaker"]) for t in turns] == [(1, 1, 2, "patient"), (2, 3, 3, "patient"),
                                                                                    (3, 4, 5, "patient")]
    assert [(t["play_s"], t["end_s"]) for t in turns] == [(0.0, 1.0), (1.5, 2.9), (3.5, 5.5)]     # each its own press
    assert [ln for t in turns for ln in t["lines"]] == lines                                         # no line moves or changes
    before, after = pages.placed(pages.entries_of(rows), turns)
    assert {k: [e["words"] for e in v] for k, v in before.items()} == {2: ["Hello.", "Where?"], 3: ["When?"]} and after == []
    # With no part of hers the turns are as the one rule of reading.py makes them: one block.
    assert turns_of(lines, []) == turns_of(lines) and [(t["first"], t["last"]) for t in turns_of(lines)] == [(1, 5)]
    assert pages.broken(reading.entries_of(lines), []) == reading.entries_of(lines)


def alone_reviewed(tmp_path, clock, machine):
    from tests.test_review_page import run_through
    worker = MadeUpWorker(live=[[ln] for ln in ALONE])
    app, client, c = run_through(tmp_path, clock, machine, nemotron_doors(worker), engine_with(label_check=[ALONE_CHECK]), pieces=6)
    assert stop_thread_done(app)        # its last write, the converter's line on the page, comes a moment after final
    return app, client, c


def said_twice(p):
    from openconsult.alba.said import ENDED, Part
    p.said.add_span(1, 1, [Part(TELLING, alba_words.TELLING, 1, None, 0.0, 0.4), Part(QUESTION, QUESTIONS[0], 1, 0, 0.5, 0.3)],
                    1.2, 0.3, {})
    p.said.end_span(1, 1, ENDED, 2.0, None)
    p.said.silence_ended(1, 1, 2.3)
    p.said.add_span(1, 2, [Part(QUESTION, QUESTIONS[3], 1, 3, 0.0, 0.4)], 3.5, 0.3, {})
    p.said.end_span(1, 2, ENDED, 4.0, None)
    p.said.silence_ended(1, 2, 4.3)


def test_ruling_4_of_15_15_both_views_of_the_review_page_draw_lines_her_part_lines_her_part_lines(tmp_path, clock, machine):
    app, client, c = alone_reviewed(tmp_path, clock, machine)
    p = app.state.parts
    assert [ln["n"] for ln in p.consultations.transcript_lines(1)] == [1, 2, 3, 4, 5]
    said_twice(p)
    raw = client.get("/consultations/1").text
    passages = raw.split('id="passages"')[1].split('id="final-transcript"')[0]
    order = [passages.index(mark) for mark in ('id="passage-1" data-first="1"', 'data-alba="1"', 'data-alba="2"',
                                                'id="passage-2" data-first="3"', 'data-alba="3"', 'id="passage-3" data-first="4"')]
    assert order == sorted(order) and 'id="passage-4"' not in passages
    advanced = raw.split('id="final-transcript"')[1]
    order = [advanced.index(mark) for mark in ('id="turn-1"', "[1–2]", 'data-alba="1"', 'data-alba="2"', 'id="turn-3"', "[3]",
                                               'data-alba="3"', 'id="turn-4"', "[4–5]")]
    assert order == sorted(order)
    for view in (passages, advanced):
        assert view.count('class="play-stretch') == 3                   # each block its own press to play
        assert [int(n) for n in re.findall(r'id="(?:passage|turn)-line-(\d+)"', view)] == [1, 2, 3, 4, 5]   # numbers unchanged
        held = re.findall(r'id="(?:passage|turn)-line-(\d+)" data-part>([^<]*)<', view)
        assert held and all(text == f"Answer {n}." for n, text in held)  # no word of a line moves from its line
    assert raw.count('class="alba-said"') == 6                          # her three parts, once in each view, never a line
    assert len(p.consultations.transcript_lines(1)) == 5


def test_ruling_4_of_15_15_with_no_part_of_hers_the_review_page_is_drawn_byte_for_byte_as_before(tmp_path, clock, machine,
                                                                                                 monkeypatch):
    app, client, c = alone_reviewed(tmp_path, clock, machine)
    now = client.get("/consultations/1").text
    monkeypatch.setattr(pages, "broken", lambda entries, times: entries)          # the page as drawn before the mend
    assert client.get("/consultations/1").text == now
    assert now.count('class="play-stretch passage-play"') == 1 and "[1–5]" in now   # one speaker alone: one block
