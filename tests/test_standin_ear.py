"""The stand-in's ear on the room (run 11b, mail 16): with it, the stand-in
answers once none of the doctor's words is still being written and the room
has been quiet for half a second, not a second of the page's quiet; never
while the room still hears him, though the page is empty for a moment; its
own voice, the moment after it and Alba are not his; an ear that heard
nothing of him leaves the rule as built; the microphone is opened only in a
consultation marked as the stand-in's and closed at its end; where it cannot
be opened the stand-in says so and waits as before; no sample is written
anywhere and none is kept; and the suite never reaches the real recorder.
Made rooms, made pages and made recorders: no microphone, no sound."""

import builtins
import io
import json
from array import array

from openconsult.alba import words as alba_words
from openconsult.bench.standin import ear as ear_module
from openconsult.bench.standin import session, tool, words
from openconsult.bench.standin.ear import Ear, level_of
from openconsult.bench.standin.turns import Ears, Spoken
from openconsult.teaching import bank


def line(n, start, end, text):
    return {"n": n, "speaker": "S1", "text": text, "start": start, "end": end, "confidence": None}


def state(lines, partial=None, alba=None, live="live", standin=True):
    return {"id": 1, "state": live, "standin": standin, "transcript": {"lines": lines, "partial": partial},
            "alba": alba or {"speaking": None, "said": []}}


class MadeRoom:
    def __init__(self, last_voice_at=None, listening=True):
        self.last_voice_at, self.listening = last_voice_at, listening


PAIN = [line(1, 0.0, 2.0, "Where is the pain?")]


# --------------------------------------------------------------- the rule

def test_mail_16_with_its_ear_it_answers_once_his_words_are_written_and_the_room_has_been_quiet_half_a_second():
    ears = Ears()
    ears.room = MadeRoom(last_voice_at=12.0)                           # his last word heard at 12.0
    ears.hear(state(PAIN, partial="where is the"), now=12.5)
    assert ears.due(13.0, speaking=False) is None                      # a word is still being written
    ears.hear(state(PAIN, partial=""), now=15.0)                       # the page has caught up, 3 s later
    turn = ears.due(15.0, speaking=False)
    assert turn is not None and turn.lines == [1]                      # at once: not a second of the page's quiet
    without = Ears()
    without.hear(state(PAIN, partial=""), now=15.0)
    assert without.due(15.0, speaking=False) is None and without.due(16.0, speaking=False) is not None


def test_mail_16_no_answer_while_the_room_still_hears_him_though_the_page_is_empty_for_a_moment():
    # As in the gate's replay as recorded: the last piece came with nothing being written, while he went on.
    ears, room = Ears(), MadeRoom(last_voice_at=20.0)
    ears.room = room
    for now in (20.25, 20.5, 20.75, 21.0, 21.25):
        room.last_voice_at = now - 0.1                                  # his voice, heard each tenth of a second
        ears.hear(state(PAIN, partial=""), now=now)
        assert ears.due(now, speaking=False) is None
    assert ears.due(21.6, speaking=False) is None                       # 0.45 s after his last voice
    assert ears.due(21.7, speaking=True) is None                        # never over its own voice
    assert ears.due(21.7, speaking=False).lines == [1]                  # half a second after it, and more


def test_mail_16_an_ear_that_heard_nothing_of_him_since_its_last_answer_leaves_the_rule_as_built():
    for room in (MadeRoom(last_voice_at=None), MadeRoom(last_voice_at=5.0, listening=False), MadeRoom(last_voice_at=9.0)):
        ears = Ears()
        ears.room = room
        ears.answered_at = 9.5                                          # its last answer, after the room's last voice
        ears.hear(state(PAIN, partial=""), now=10.0)
        assert ears.due(10.9, speaking=False) is None
        assert ears.due(11.0, speaking=False).lines == [1]


def test_mail_16_her_question_keeps_its_own_path_with_the_ear():
    ears = Ears()
    ears.room = MadeRoom(last_voice_at=1.0)
    asked = {"n": 1, "span": 1, "label": alba_words.ALBA_ASKED, "words": "Do you have jaw pain?", "began_s": 3.0, "mark": None}
    ears.hear(state([], alba={"speaking": {"span": 1}, "said": [asked]}), now=20.0)
    assert ears.due(25.0, speaking=False) is None
    ears.hear(state([], alba={"speaking": None, "said": [asked]}), now=26.0)
    assert ears.due(26.2, speaking=False) is None and ears.due(26.3, speaking=False).alba


# ------------------------------------------------- what the ear counts as his

def standin(tmp_path, said=None, make_ear=None):
    return tool.Standin(MadeDoor(), MadeVoice(), bank.read_bank().cases[3].scenario, tool.Record(tmp_path, clock=lambda: 0.0),
                        4, "A", (said if said is not None else []).append, make_ear=make_ear)


class MadeDoor:
    def ask(self, job, user, sampling=None):
        return type("Result", (), {"ok": True, "answer": {"reply": "It is at the side.", "facts_used": []}, "failure": None,
                                   "detail": "", "wall_ms": 1})()


class MadeVoice:
    def speak(self, text, clock):
        return {"first_sound_at": 50.0, "sound_end_at": 54.0, "first_s": 0.1, "make_s": 0.1, "error": None}


def test_mail_16_its_own_voice_the_moment_after_it_and_alba_are_not_his(tmp_path):
    s = standin(tmp_path)
    assert not s.counts(10.0)                                           # no page heard yet: Alba's state unknown
    s.ears.hear(state([]), now=1.0)
    assert s.counts(10.0)
    s.speaking = True
    assert not s.counts(10.0)                                           # while it speaks
    s.speaking = False
    s.ears.spoken.append(Spoken(["it"], 50.0, 54.0))
    assert not s.counts(54.2) and s.counts(54.4)                        # the moment after its sound
    s.ears.hear(state([], alba={"speaking": {"span": 1}, "said": []}), now=60.0)
    assert not s.counts(60.5)                                           # while Alba speaks


# --------------------------------------------------- opened, closed, unopened

class MadeEar:
    made = []

    def __init__(self, counts, opens=True):
        self.counts, self.opens, self.stopped, self.listening, self.last_voice_at = counts, opens, False, False, None
        self.reason = None if opens else "made: no such device"
        MadeEar.made.append(self)

    def start(self):
        self.listening = self.opens
        return self.opens

    def stop(self):
        self.stopped, self.listening = True, False


class MadeSocket:
    def __init__(self, states):
        self.states = list(states)

    def send(self, text):
        pass

    def recv(self, timeout=None):
        if not self.states:
            raise TimeoutError
        return json.dumps({"type": "state", "state": self.states.pop(0)})


def records(folder):
    return [json.loads(x) for x in (folder / tool.RECORD).read_text().splitlines()]


def test_mail_16_the_ear_is_opened_only_in_a_marked_consultation_and_closed_at_its_end(tmp_path):
    MadeEar.made = []
    s = standin(tmp_path / "silent", make_ear=MadeEar)
    (tmp_path / "silent").mkdir()
    s.follow(MadeSocket([state([], live="stopping", standin=False)]), state([], standin=False), 0.001, session.BEAT, silent=True)
    assert MadeEar.made == []                                           # never opened where it is silent
    said = []
    (tmp_path / "marked").mkdir()
    s = standin(tmp_path / "marked", said, make_ear=MadeEar)
    seen = []
    original = s.heard
    s.heard = lambda st: seen.append(s.ears.room) or original(st)
    s.follow(MadeSocket([state([], live="stopping")]), state([]), 0.001, session.BEAT)
    assert len(MadeEar.made) == 1 and seen and seen[0] is MadeEar.made[0]   # listening while live
    assert MadeEar.made[0].stopped and s.ears.room is None                  # closed at its end
    assert words.EAR_LISTENING in said
    assert [r for r in records(tmp_path / "marked") if r["kind"] == "ear"] == [{"kind": "ear", "at": 0.0, "listening": True}]


def test_mail_16_where_the_microphone_cannot_be_opened_it_says_so_and_waits_as_before(tmp_path):
    said = []
    s = standin(tmp_path, said, make_ear=lambda counts: MadeEar(counts, opens=False))
    s.follow(MadeSocket([state([], live="stopping")]), state([]), 0.001, session.BEAT)
    assert words.EAR_UNOPENED.format(reason="made: no such device") in said and s.ears.room is None
    assert [r["listening"] for r in records(tmp_path) if r["kind"] == "ear"] == [False]
    # The ear itself: a recorder that cannot run, and one that gives no sound.
    refused = Ear(lambda at: True, popen=lambda *a, **k: (_ for _ in ()).throw(FileNotFoundError(2, "No such file")))
    assert refused.start() is False and refused.reason == "No such file" and not refused.listening


def test_mail_16_a_recorder_that_gives_no_sound_is_not_trusted(monkeypatch):
    monkeypatch.setattr(ear_module, "FIRST_S", 0.2)
    made = MadeProcess(b"")
    e = Ear(lambda at: True, popen=lambda *a, **k: made)
    assert e.start() is False and "no sound" in e.reason and made.terminated


# --------------------------------------------------------- nothing is kept

class MadeProcess:
    def __init__(self, data):
        self.stdout, self.terminated, self.code = io.BytesIO(data), False, None

    def poll(self):
        return self.code

    def terminate(self):
        self.terminated, self.code = True, 0

    def wait(self, timeout=None):
        return 0

    def kill(self):
        self.code = -9


def tone(level_db, seconds, rate=16000):
    """A square wave at the given level: every sample the same size, so its level is exact."""
    a = round(32768 * 10 ** (level_db / 20))
    return array("h", [a if (k // 8) % 2 else -a for k in range(int(rate * seconds))]).tobytes()


def test_mail_16_the_level_of_a_tenth_of_a_second():
    assert abs(level_of(tone(-20.0, 0.1)) - (-20.0)) < 0.01
    assert level_of(bytes(3200)) == float("-inf")
    assert level_of(tone(-30.0, 0.1)) > ear_module.SPEECH_DB > level_of(tone(-40.0, 0.1))


def test_mail_16_no_sample_is_written_anywhere_and_none_is_kept(tmp_path, monkeypatch):
    sound = tone(-20.0, 1.0) + tone(-45.0, 1.0)
    opened = []
    real_open = builtins.open

    def watched_open(file, mode="r", *args, **kwargs):
        opened.append((str(file), mode))
        return real_open(file, mode, *args, **kwargs)

    monkeypatch.setattr(builtins, "open", watched_open)
    clock = iter(k * 0.1 for k in range(1000))
    e = Ear(lambda at: True, clock=lambda: next(clock), popen=lambda *a, **k: MadeProcess(sound))
    assert e.start() is True
    e._thread.join(5)
    assert [m for _, m in opened if any(c in m for c in "wax+")] == []          # nothing opened to write
    assert abs(e.last_voice_at - 0.9) < 1e-9 and e.level_db < -44              # the voice's last tenth, the level now
    kept = [v for v in vars(e).values() if isinstance(v, (bytes, bytearray, memoryview, array, list))]
    assert kept == []                                                           # no sample held
    for path in tmp_path.rglob("*"):
        assert not path.is_file() or sound[:3200] not in path.read_bytes()


def test_mail_16_in_the_suite_the_ear_never_reaches_the_real_recorder():
    command = ear_module.recorder_command()
    assert command[0].endswith("no-microphone-in-the-suite") and "pw-record" not in " ".join(command)
    e = Ear(lambda at: True)
    assert e.start() is False and not e.listening
