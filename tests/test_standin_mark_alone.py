"""The stand-in and a line of a mark alone (run 11b, mail 19): a line that
holds no word is never a turn of the doctor's, whoever spoke it, with the
ear on the room or without; it waits for a line of his with words and goes
with it, in the order they stand on the page; her question keeps its own
path. In the fourth sitting a full stop alone, written inside the
stand-in's own answer, was sent as his turn before his words were on the
page. Made lines and a made room: no model, no microphone, no sound."""

from openconsult.alba import words as alba_words
from openconsult.bench.standin.turns import Ears, Spoken


def line(n, start, end, text):
    return {"n": n, "speaker": "S2", "text": text, "start": start, "end": end, "confidence": None}


def state(lines, partial="", alba=None):
    return {"id": 1, "state": "live", "standin": True, "transcript": {"lines": lines, "partial": partial},
            "alba": alba or {"speaking": None, "said": []}}


class MadeRoom:
    def __init__(self, last_voice_at=None, listening=True):
        self.last_voice_at, self.listening = last_voice_at, listening


MARKS = [line(1, 82.88, 82.96, "."), line(2, 83.0, 83.1, "?")]
HIS = line(3, 89.6, 90.4, "Off how?")


def test_mail_19_a_line_of_a_mark_alone_makes_no_turn_with_the_ear_or_without():
    for room in (MadeRoom(last_voice_at=89.8), None):
        ears = Ears()
        ears.room = room
        ears.hear(state(MARKS), now=84.2)
        for now in (85.0, 90.4, 95.0, 120.0):
            assert ears.due(now, speaking=False) is None
        assert ears.pending.lines == [1, 2]                                # waiting, not dropped


def test_mail_19_whoever_spoke_it_a_mark_inside_its_own_answer_makes_no_turn():
    ears = Ears()
    ears.spoken = [Spoken(["that", "is", "true"], began=81.5, ended=86.9)]   # its own answer, sounding then
    ears.hear(state([line(1, 82.88, 82.96, ".")]), now=84.2)
    assert ears.own == [] and ears.pending.lines == [1]                    # no words: its own rule cannot know it
    assert ears.due(95.0, speaking=False) is None


def test_mail_19_the_mark_goes_with_his_next_line_of_words():
    ears = Ears()
    ears.room = MadeRoom(last_voice_at=89.8)
    ears.hear(state(MARKS), now=84.2)
    assert ears.due(90.33, speaking=False) is None                         # the fourth sitting's moment: nothing sent
    ears.hear(state(MARKS + [HIS]), now=92.0)
    turn = ears.due(92.0, speaking=False)
    assert turn is not None and turn.lines == [1, 2, 3] and turn.doctor() == ". ? Off how?"


def test_mail_19_a_line_with_a_word_is_answered_as_built():
    for text in ("Okay.", "uh"):
        ears = Ears()
        ears.room = MadeRoom(last_voice_at=89.8)
        ears.hear(state([line(1, 89.6, 90.4, text)]), now=92.0)
        assert ears.due(92.5, speaking=False).lines == [1]


def test_mail_19_her_question_keeps_its_own_path_with_a_mark_waiting():
    ears = Ears()
    asked = {"n": 1, "span": 1, "label": alba_words.ALBA_ASKED, "words": "Do you have jaw pain?", "began_s": 84.0, "mark": None}
    ears.hear(state(MARKS[:1], alba={"speaking": {"span": 1}, "said": [asked]}), now=84.2)
    assert ears.due(90.0, speaking=False) is None
    ears.hear(state(MARKS[:1], alba={"speaking": None, "said": [asked]}), now=96.0)
    turn = ears.due(96.4, speaking=False)
    assert turn is not None and turn.alba and turn.texts == [".", "Do you have jaw pain?"]
