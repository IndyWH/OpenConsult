"""The stand-in patient as a tool (spec 15.15, rulings 8, 36, 39 and 40;
the details of run 11b; the plan review's point 7): it never answers its
own lines, known by time first; it answers a doctor's line that began after
its sound and the allowance whatever words it holds; it waits for the quiet
after the doctor and for the end of Alba's silence; never her telling, not
a stopped question; one answer a turn; a failed call says nothing and is
recorded; silent in a consultation not marked; the password is typed once
and stands in no argv, environment, file, record or output; and a reader
on the sound socket changes nothing. Made pages, a made engine and a made
voice: no sound, no model."""

import io
import json
import os
import sys

import pytest

from openconsult.alba import words as alba_words
from openconsult.bench import cli, standin_commands
from openconsult.bench.standin import session, tool, words
from openconsult.bench.standin.turns import Ears
from openconsult.teaching import bank
from tests.test_sound import CAPTURE, PIECE, socket_to, started  # noqa: F401 - the fixture of a running consultation

REPLY = "It started about three weeks ago on the right side of my head"


def line(n, start, end, text):
    return {"n": n, "speaker": "S1", "text": text, "start": start, "end": end, "confidence": None}


def state(lines, partial=None, alba=None, live="live", standin=True):
    return {"id": 1, "state": live, "standin": standin, "transcript": {"lines": lines, "partial": partial},
            "alba": alba or {"speaking": None, "said": []}}


# --------------------------------------------------------------- its ears

def test_point_7c_its_own_line_is_known_by_time_first_and_a_doctors_later_line_is_answered_whatever_it_holds():
    ears = Ears()
    ears.hear(state([line(1, 0.0, 2.0, "Where is the headache?")]), now=102.5)     # the clock: wall = recording + 100.5
    assert ears.offset == 100.5
    spoken = ears.spoke(REPLY, 103.0)
    spoken.began, spoken.ended = 103.0, 107.0
    # Its own reply, heard back: began during its sound, its words.
    ears.hear(state([line(1, 0.0, 2.0, "Where is the headache?"), line(2, 2.6, 6.4, "It started about three weeks ago")]), now=108.0)
    assert ears.own == [2]
    # The doctor quotes three of its words in a row, but begins after its sound and the allowance (107 + 6): the doctor's.
    ears.hear(state([line(1, 0.0, 2.0, "x"), line(2, 2.6, 6.4, "x"), line(3, 14.0, 16.0, "So about three weeks ago, on the right?")]),
              now=117.0)
    assert ears.own == [2] and ears.pending.lines == [1, 3]
    # Within the allowance, but none of its words: the doctor's too.
    ears.hear(state([line(4, 7.0, 8.0, "Any jaw pain?")]), now=118.0)
    assert 4 in ears.pending.lines


def test_ruling_39_it_answers_after_a_second_of_quiet_and_a_change_of_the_partial_waits_again():
    ears = Ears()
    ears.hear(state([line(1, 0.0, 2.0, "Where is the pain?")]), now=10.0)
    assert ears.due(10.5, speaking=False) is None
    ears.hear(state([line(1, 0.0, 2.0, "Where is the pain?")], partial="And"), now=10.8)     # the doctor goes on
    assert ears.due(11.5, speaking=False) is None
    # Restated in run 11b, mail 13: no answer while a word is still being written, then one second more. Before:
    #     assert ears.due(11.9, speaking=True) is None
    #     turn = ears.due(11.9, speaking=False)        # with "And" still being written
    #     assert turn.lines == [1] and turn.doctor() == "Where is the pain?" and ears.due(20.0, speaking=False) is None
    assert ears.due(11.9, speaking=False) is None                                            # "And" is still being written
    ears.hear(state([line(1, 0.0, 2.0, "Where is the pain?"), line(2, 2.4, 2.6, "And")], partial=""), now=12.0)
    assert ears.due(12.9, speaking=False) is None
    assert ears.due(13.0, speaking=True) is None                                             # never over its own voice
    turn = ears.due(13.0, speaking=False)
    assert turn.lines == [1, 2] and turn.doctor() == "Where is the pain? And" and ears.due(20.0, speaking=False) is None


def answers_of(ears, moments):
    """Feed the page's states at their moments (now, lines, partial) and ask at each; the moments of its answers."""
    got = []
    for now, lines_, partial in moments:
        ears.hear(state(lines_, partial=partial), now=now)
        if ears.due(now, speaking=False) is not None:
            got.append(now)
    return got


def test_mail_13_no_answer_while_a_word_is_still_being_written_however_long_the_page_stands_still():
    ears = Ears()
    first = [line(1, 0.0, 2.0, "Where is the pain?")]
    still = [(10.0 + k, first, "and how long") for k in range(0, 61, 2)]                    # a minute, unchanged
    assert answers_of(ears, still) == []
    assert answers_of(ears, [(71.0, first, ""), (71.9, first, ""), (72.0, first, "")]) == [72.0]


def test_mail_13_no_answer_before_one_second_has_passed_since_the_page_last_changed():
    ears = Ears()
    lines_ = [line(1, 0.0, 2.0, "Where is the pain?")]
    assert answers_of(ears, [(10.0, lines_, ""), (10.5, lines_, ""), (10.99, lines_, "")]) == []
    assert answers_of(ears, [(11.0, lines_, "")]) == [11.0]


def test_mail_13_one_answer_to_a_line_that_came_in_many_pieces():
    # As the gate's replay showed it: the line being written changes about once a second, final pieces come out
    # while he goes on, a quiet of up to 1.94 s while he still speaks, and the partial empties only after his last word.
    ears = Ears()
    pieces = [line(1, 0.0, 2.6, "I'm concerned you have"), line(2, 2.9, 5.8, "a condition called giant cell arteritis"),
              line(3, 6.1, 9.0, "it's inflammation of the arteries"), line(4, 9.3, 11.2, "at the temple")]
    partials = ["I'm", "I'm concerned", "I'm concerned you have", "a condition", "a condition called giant",
                "it's inflammation", "it's inflammation of the", "at the", "at the temple"]
    moments, shown, t = [], [], 100.0
    for k, partial in enumerate(partials):
        if k in (3, 5, 7):
            shown = pieces[:{3: 1, 5: 2, 7: 3}[k]]
        stands = 1.94 if k == 4 else 1.0                       # looked at each beat while it stands
        moments += [(round(t + 0.25 * b, 2), list(shown), partial) for b in range(int(stands / 0.25) + 1) if 0.25 * b < stands]
        t += stands
    end = t + 2.9                                              # his last word at t; the partial empties 2.9 s later
    moments += [(round(end + 0.25 * b, 2), pieces, "") for b in range(0, 25)]
    got = answers_of(ears, moments)
    assert got == [end + 1.0]


def test_mail_13_the_line_being_written_emptied_for_a_moment_in_mid_speech_as_in_the_gates_replay_as_recorded():
    # Two cases of the replay as recorded: his next line began 1.5 s after the last; the last line's final piece
    # came with the partial empty, and his new words were written 0.53 s and 1.02 s later. The tool looks at a state
    # 0.125 s after it comes, then at each beat of 0.25 s: so 0.375, 0.625 and 0.875 s after the empty page came, and
    # the new words, come at 1.02 s, are looked at 1.145 s after it, before one second of quiet from the first look.
    for came, then, new in ((214.503, 0.53, "it's treatable"), (263.504, 1.02, "you came and you told")):
        ears = Ears()
        before = [line(1, 180.0, 194.6, "on its own the headache would be one thing")]
        ears.hear(state(before, partial="concerned you have a condition called"), now=came - 2.7)
        last = before + [line(2, 194.9, 211.3, "concerned you have a condition")]
        looks = [(came + d, last, "") for d in (0.125, 0.375, 0.625, 0.875) if d < then]
        looks += [(came + then + 0.125, last, new), (came + then + 0.375, last, new), (came + then + 0.625, last, new)]
        assert answers_of(ears, looks) == []


def alba_entry(n, span, label, words_, mark=None):
    return {"n": n, "span": span, "label": label, "words": words_, "began_s": 3.0, "mark": mark}


def test_ruling_39_her_question_is_answered_after_her_silence_and_the_margin_never_her_telling_nor_a_stopped_one():
    ears = Ears()
    telling = alba_entry(1, 1, alba_words.ALBA_SAID, "Hello. I am Alba, a computer voice.")
    asked = alba_entry(2, 1, alba_words.ALBA_ASKED, "Do you have jaw pain when chewing?")
    ears.hear(state([], alba={"speaking": {"span": 1}, "said": [telling, asked]}), now=20.0)
    assert ears.due(25.0, speaking=False) is None                                             # she is still speaking
    ears.hear(state([], alba={"speaking": None, "said": [telling, asked]}), now=26.0)        # her silence has ended
    assert ears.due(26.2, speaking=False) is None
    turn = ears.due(26.3, speaking=False)
    assert turn.alba and turn.texts == ["Do you have jaw pain when chewing?"]
    stopped = alba_entry(3, 2, alba_words.ALBA_ASKED, "Any change in", mark="stopped")
    ears.hear(state([], alba={"speaking": None, "said": [telling, asked, stopped]}), now=40.0)
    assert ears.due(45.0, speaking=False) is None


TELLING = "Hello. I am Alba, a computer voice. Your doctor has asked me to ask you a question."
QUESTION = "Do you have jaw pain when chewing?"
HIS = "Any trouble with your eyes?"


def her_span(question_mark=None, question_at=12.0):
    """Her span 1 as the page states it: the telling, then the question (or the question stopped)."""
    return [{**alba_entry(1, 1, alba_words.ALBA_SAID, TELLING), "began_s": 11.0},
            {**alba_entry(2, 1, alba_words.ALBA_ASKED, QUESTION, mark=question_mark), "began_s": question_at}]


def test_mail_14_a_line_of_his_made_final_while_she_speaks_gets_no_answer_of_its_own_and_goes_with_her_question():
    ears = Ears()
    his = [line(1, 9.0, 10.5, HIS)]                                        # spoken before the tap, final during her span
    speaking = {"speaking": {"span": 1}, "said": her_span()}
    for now in (20.0, 21.0, 22.5, 25.0):                                    # the page empty of his words, quiet for 5 s
        ears.hear(state(his, partial="", alba=speaking), now=now)
        assert ears.due(now, speaking=False) is None
    ears.hear(state(his, partial="", alba={"speaking": None, "said": her_span()}), now=26.0)    # her silence has ended
    assert ears.due(26.2, speaking=False) is None                                               # the margin
    turn = ears.due(26.3, speaking=False)
    assert turn.alba and turn.lines == [1] and turn.texts == [HIS, QUESTION]                     # one turn, as on the page
    assert ears.due(40.0, speaking=False) is None                                               # and one answer


def test_mail_14_his_line_and_her_question_stand_in_the_turn_in_the_order_they_stand_on_the_page():
    ears = Ears()
    later = [line(1, 14.0, 15.0, HIS)]                                      # his words begun after her question's place
    ears.hear(state(later, partial="", alba={"speaking": {"span": 1}, "said": her_span(question_at=12.0)}), now=20.0)
    ears.hear(state(later, partial="", alba={"speaking": None, "said": her_span(question_at=12.0)}), now=26.0)
    assert ears.due(26.3, speaking=False).texts == [QUESTION, HIS]


def test_mail_14_the_model_is_given_his_line_and_her_question_in_one_answer(tmp_path):
    door, voice, said = MadeDoor(), MadeVoice(), []
    moments = iter([20.0, 22.0, 26.0, 26.4, 26.5, 26.6] + [27.0] * 20)
    standin = tool.Standin(door, voice, bank.read_bank().cases[3].scenario, tool.Record(tmp_path, clock=lambda: 0.0), 4, "A",
                           said.append, clock=lambda: next(moments))
    his = [line(1, 9.0, 10.5, HIS)]
    standin.heard(state(his, partial="", alba={"speaking": {"span": 1}, "said": her_span()}))
    standin.heard(state(his, partial="", alba={"speaking": {"span": 1}, "said": her_span()}))
    assert standin.thread is None and door.asked == []                     # nothing begun while she speaks
    standin.heard(state(his, partial="", alba={"speaking": None, "said": her_span()}))
    standin.heard(state(his, partial="", alba={"speaking": None, "said": her_span()}))
    standin.thread.join(5)
    assert len(door.asked) == 1 and voice.said == [REPLY]
    message = door.asked[0][1]
    assert HIS in message and QUESTION in message and message.index(HIS) < message.index(QUESTION) and TELLING not in message
    answer = [r for r in records(tmp_path) if r["kind"] == "answer"]
    assert len(answer) == 1 and answer[0]["alba"] is True and answer[0]["lines"] == [1]


def test_mail_14_when_her_question_was_stopped_his_lines_wait_for_his_own_rule_once_she_no_longer_speaks():
    ears = Ears()
    his = [line(1, 9.0, 10.5, HIS)]
    ears.hear(state(his, partial="", alba={"speaking": {"span": 1}, "said": her_span(question_mark="stopped")}), now=20.0)
    assert ears.due(25.0, speaking=False) is None
    ears.hear(state(his, partial="", alba={"speaking": None, "said": her_span(question_mark="stopped")}), now=26.0)
    assert ears.due(26.2, speaking=False) is None
    turn = ears.due(26.3, speaking=False)
    assert not turn.alba and turn.lines == [1] and turn.texts == [HIS]
    # and with a word of his still being written, his own rule waits as it always does
    ears2 = Ears()
    ears2.hear(state(his, partial="and the", alba={"speaking": {"span": 1}, "said": her_span(question_mark="stopped")}), now=20.0)
    ears2.hear(state(his, partial="and the", alba={"speaking": None, "said": her_span(question_mark="stopped")}), now=26.0)
    assert ears2.due(30.0, speaking=False) is None


def test_mail_14_her_telling_of_ruling_12_is_still_never_answered():
    ears = Ears()
    telling_alone = [{**alba_entry(1, 1, alba_words.ALBA_SAID, TELLING), "began_s": 11.0}]
    ears.hear(state([], alba={"speaking": {"span": 1}, "said": telling_alone}), now=20.0)
    ears.hear(state([], alba={"speaking": None, "said": telling_alone}), now=26.0)
    assert ears.due(26.3, speaking=False) is None and ears.due(60.0, speaking=False) is None
    ears.hear(state([line(1, 30.0, 31.0, HIS)], partial="", alba={"speaking": None, "said": telling_alone}), now=61.0)
    turn = ears.due(62.0, speaking=False)
    assert not turn.alba and TELLING not in turn.texts and turn.texts == [HIS]


# ------------------------------------------------------- its answers, made

class MadeDoor:
    def __init__(self, ok=True):
        self.asked, self.ok = [], ok

    def ask(self, job, user, sampling=None):
        self.asked.append((job, user))
        return type("Result", (), {"ok": self.ok, "answer": {"reply": REPLY, "facts_used": ["onset"]} if self.ok else None,
                                   "failure": None if self.ok else "timeout", "detail": "made", "wall_ms": 900})()


class MadeVoice:
    def __init__(self):
        self.said = []

    def speak(self, text, clock):
        self.said.append(text)
        return {"first_sound_at": 50.0, "sound_end_at": 54.0, "first_s": 0.07, "make_s": 1.2, "error": None}


def run_turn(tmp_path, door, lines_, now=10.0):
    case = bank.read_bank().cases[3]
    voice, said = MadeVoice(), []
    clock = iter([now, now + 2.0, now + 3.0, now + 3.5, now + 4.0, now + 9.0, now + 9.5])
    standin = tool.Standin(door, voice, case.scenario, tool.Record(tmp_path, clock=lambda: 0.0), 4, "A", said.append,
                           clock=lambda: next(clock))
    standin.heard(state(lines_))
    standin.heard(state(lines_))                                  # two seconds later: the quiet has passed
    standin.thread.join(5)
    return standin, voice, said


def records(folder):
    return [json.loads(x) for x in (folder / tool.RECORD).read_text().splitlines()]


def test_ruling_39_one_answer_a_turn_through_the_patient_job_and_its_record(tmp_path):
    door = MadeDoor()
    standin, voice, said = run_turn(tmp_path, door, [line(1, 0.0, 2.0, "Where is the headache?")])
    standin.heard(state([line(1, 0.0, 2.0, "Where is the headache?")]))
    assert len(door.asked) == 1 and door.asked[0][0] == "teaching_patient" and voice.said == [REPLY]
    answer = [r for r in records(tmp_path) if r["kind"] == "answer"]
    assert len(answer) == 1 and answer[0]["lines"] == [1] and answer[0]["reply"] == REPLY and answer[0]["voice"] == "A"
    assert words.HEARD_DOCTOR.format(n=1) in said and words.ANSWERING in said


def test_R30_a_failed_call_says_nothing_and_is_recorded(tmp_path):
    standin, voice, said = run_turn(tmp_path, MadeDoor(ok=False), [line(1, 0.0, 2.0, "Where is the headache?")])
    assert voice.said == [] and [r["kind"] for r in records(tmp_path)][-1] == "failed"
    assert words.NO_REPLY.format(reason="timeout") in said


class MadeSocket:
    def __init__(self, states):
        self.states, self.sent = list(states), []

    def send(self, text):
        self.sent.append(text)

    def recv(self, timeout=None):
        if not self.states:
            raise TimeoutError
        return json.dumps({"type": "state", "state": self.states.pop(0)})

    def close(self):
        pass


def test_ruling_36_in_a_consultation_not_marked_it_hears_nothing_and_says_nothing(tmp_path):
    door, voice = MadeDoor(), MadeVoice()
    standin = tool.Standin(door, voice, bank.read_bank().cases[3].scenario, tool.Record(tmp_path), 4, "A", lambda s: None)
    lines_ = [line(1, 0.0, 2.0, "Where is the headache?")]
    sock = MadeSocket([state(lines_, standin=False)] * 6 + [state(lines_, live="stopping", standin=False)])
    standin.follow(sock, state(lines_, standin=False), 0.001, session.BEAT, silent=True)
    assert door.asked == [] and voice.said == [] and set(sock.sent) == {session.BEAT}


# ----------------------------------------------------------- the voice rule

def test_the_draft_rule_takes_the_first_voice_whose_label_fits_the_patient():
    cast = [{"name": "H", "sex": "M", "older": False}, {"name": "A", "sex": "F", "older": False},
            {"name": "V05", "sex": "F", "older": None}, {"name": "V07", "sex": "F", "older": True}]
    assert tool.choose_voice(cast, {"sex": "female", "age": 71})[0] == "V07"
    assert tool.choose_voice(cast, {"sex": "female", "age": 30})[0] == "A"
    assert tool.choose_voice(cast[:3], {"sex": "female", "age": 71})[0] == "V05"
    assert tool.choose_voice(cast[:2], {"sex": "female", "age": 71})[0] == "A"
    assert tool.choose_voice(cast[1:], {"sex": "male", "age": 40})[0] is None


def test_ruling_36_the_cast_file_names_made_voices_with_source_and_licence_and_never_V03_V15_or_a_clip():
    text = tool.CAST.read_text(encoding="utf-8")
    cast = json.loads(text)["voices"]
    names = [v["name"] for v in cast]
    assert len(names) == len(set(names)) == 58 and not {"V03", "V15"} & set(names)
    assert ".wav" not in text and "safetensors" not in text
    for voice in cast:
        assert voice["sex"] in ("F", "M") and voice["older"] in (True, False) and voice["source"]
        assert voice["licence"] in ("CC BY 4.0", "CC0 1.0")
    # The patient of the trial's case: a woman of 71.
    assert tool.choose_voice(cast, bank.read_bank().cases[3].scenario["patient"]) == (
        "V01", words.VOICE_WHY_FITS.format(sex="female", older="older"))


# ------------------------------------------------------------ the password

MADE_PASSWORD = "made-password-of-a-made-user-7"


def test_ruling_40_no_option_of_the_command_takes_a_password_and_it_is_typed_once_with_letters_hidden():
    parser = cli.argparse.ArgumentParser()
    standin_commands.add_standin_commands(parser.add_subparsers())
    options = {o for action in parser._subparsers._group_actions[0].choices["standin"]._actions for o in action.option_strings}
    assert not any("pass" in o or "secret" in o or "key" in o for o in options)
    asked = []
    tty = type("Tty", (io.StringIO,), {"isatty": lambda self: True})()
    assert session.read_password("http://127.0.0.1:8765", tty, ask=lambda p: asked.append(p) or MADE_PASSWORD) == MADE_PASSWORD
    assert asked == [words.PASSWORD_ASK.format(address="http://127.0.0.1:8765")]
    said = []
    assert session.read_password("x", io.StringIO(MADE_PASSWORD + "\nnext line\n"), ask=None, say=said.append) == MADE_PASSWORD
    assert said == [words.PASSWORD_NO_TERMINAL]


def test_ruling_40_the_password_goes_to_127_0_0_1_alone():
    for address in ("http://localhost:8765", "https://127.0.0.1:8765", "http://192.168.0.2:8765", "http://127.0.0.1"):
        with pytest.raises(session.Refused):
            session.App(address)
    assert session.App("http://127.0.0.1:8765/").base == "http://127.0.0.1:8765"


class MadeApp:
    base = "http://127.0.0.1:8765"

    def __init__(self, address):
        self.got = []

    def sign_in(self, password):
        self.got.append(password)
        return True

    def newest(self):
        return 0

    def socket(self, n):
        return MadeSocket([state([], live="stopping")]), state([], live="live", standin=True)


def test_mail_10_a_player_that_does_not_take_the_silence_ends_the_tool_before_any_sign_in(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(standin_commands.install.paths, "default_data_folder", lambda: tmp_path / "app-data")
    monkeypatch.setattr(standin_commands.install, "installed", lambda folder: True)
    monkeypatch.setattr(standin_commands, "player_command", lambda rate: ["/made/pw-play", "--raw"])
    tried = []
    monkeypatch.setattr(standin_commands, "try_player", lambda command: tried.append(command) or False)
    argv = ["standin", "--app", "http://127.0.0.1:8765", "--case", "4", "--voices", str(tmp_path / "voices"), "--program",
            str(tmp_path / "program"), "--record", str(tmp_path / "record"), "--kind", "vllm", "--engine", "http://127.0.0.1:8172"]
    parser = cli.argparse.ArgumentParser()
    standin_commands.add_standin_commands(parser.add_subparsers())
    asked = []
    code = standin_commands.cmd_standin(parser.parse_args(argv), say=print, read_password=lambda address: asked.append(1) or "x",
                                        make_app=lambda address: pytest.fail("no app is reached when the player refuses"))
    assert code == 5 and tried == [["/made/pw-play", "--raw"]] and not asked
    assert words.PLAYER_REFUSED in capsys.readouterr().out


def test_ruling_40_the_password_stands_in_no_argv_environment_file_record_or_output(tmp_path, monkeypatch, capsys):
    program = tmp_path / "program"
    monkeypatch.setattr(standin_commands.install.paths, "default_data_folder", lambda: tmp_path / "app-data")
    monkeypatch.setattr(standin_commands.install, "installed", lambda folder: True)
    monkeypatch.setattr(standin_commands, "player_command", lambda rate: ["/made/pw-play"])
    (tmp_path / "voices").mkdir()
    (tmp_path / "voices" / "A.safetensors").write_bytes(b"made")
    made_voice = type("V", (), {"start": lambda self: {"load_s": 1.0, "cores": "all cores"}, "close": lambda self: None,
                                "hush": lambda self: None})
    argv = ["standin", "--app", "http://127.0.0.1:8765", "--case", "4", "--voices", str(tmp_path / "voices"), "--program",
            str(program), "--record", str(tmp_path / "record"), "--kind", "vllm", "--engine", "http://127.0.0.1:8172", "--voice", "A"]
    parser = cli.argparse.ArgumentParser()
    standin_commands.add_standin_commands(parser.add_subparsers())
    args = parser.parse_args(argv)
    (tmp_path / "record").mkdir()
    apps = []
    code = standin_commands.cmd_standin(args, say=print, read_password=lambda address: MADE_PASSWORD,
                                        make_voice=lambda folder, voice: made_voice(),
                                        make_app=lambda address: apps.append(MadeApp(address)) or apps[-1],
                                        open_door=lambda a: (MadeDoor(), None, None))
    assert code == 0 and apps[0].got == [MADE_PASSWORD]                       # it reached the sign-in, and only there
    out = capsys.readouterr()
    assert MADE_PASSWORD not in out.out + out.err
    assert MADE_PASSWORD not in " ".join(argv + sys.argv) and MADE_PASSWORD not in json.dumps(dict(os.environ))
    for path in tmp_path.rglob("*"):
        if path.is_file():
            assert MADE_PASSWORD.encode() not in path.read_bytes(), path
    assert [r["kind"] for r in records(tmp_path / "record")][:2] == ["signed_in", "voice"]


# ----------------------------------------------------------- the reader

def test_ruling_8_a_reader_that_beats_and_leaves_changes_nothing_in_the_consultation(started, tmp_path):  # noqa: F811
    app, client, worker = started
    consultation = app.state.parts.running[1]
    with socket_to(client, "/consultations/1/sound") as page:
        page.send_text(json.dumps(CAPTURE))
        page.receive_text()
        page.send_bytes(PIECE)
        settled(page, worker)
        before = (consultation.page_state()["transcript"], consultation.page_state()["alba"], len(worker.requests),
                  consultation.version)
        with socket_to(client, "/consultations/1/sound") as reader:
            reader.receive_text()
            for _ in range(4):
                reader.send_text(session.BEAT)
        after = (consultation.page_state()["transcript"], consultation.page_state()["alba"], len(worker.requests),
                 consultation.version)
        assert after == before                                  # no sound, no line, no span of hers, no change of state
        page.send_bytes(PIECE)                                  # the doctor's page goes on as before
        settled(page, worker)
        assert len(worker.requests) > before[2]


def settled(page, worker):
    """The doctor's sound heard to its end: the made worker asked nothing new for half a second."""
    import time
    seen, still = -1, 0
    while still < 5:
        time.sleep(0.1)
        still = still + 1 if len(worker.requests) == seen else 0
        seen = len(worker.requests)
