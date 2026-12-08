"""The stand-in's commands of openconsult-bench (spec 15.15, rulings 33, 36,
39 and 40; the details of run 11b): standin-install builds its voice
program into a folder given by its path; standin signs in to the app on
this computer and plays the patient of a case of the teaching bank in a
saved voice of the cast. The password is typed once with the letters
hidden: no option, file or environment gives it."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Callable

from openconsult.bench.standin import install, session, words
from openconsult.bench.standin.ear import Ear
from openconsult.bench.standin.tool import CAST, Record, Standin, choose_voice, find
from openconsult.bench.standin.voice import Voice, player_command, try_player
from openconsult.teaching import bank

KINDS = ("vllm", "ollama")          # the engines of this computer alone: the stand-in calls no service


def cmd_standin_install(args, say: Callable | None = None) -> int:
    from openconsult.bench.cli import say as bench_say
    return install.install(Path(args.folder), say or bench_say)


def _checks(args, say: Callable):
    """What must hold before a password is asked: the player, and that it takes a moment of silence; the program,
    the record's folder, the case and the voice."""
    if player_command(24000) is None:
        say(words.NO_PLAYER)
        return 5
    if not try_player(player_command(24000)):          # once, at the start: so a silent player never reaches a room
        say(words.PLAYER_REFUSED)
        return 5
    if not install.installed(Path(args.program)):
        say(words.NOT_BUILT)
        return 7
    place = install.refused(Path(args.record))
    if place is not None:
        say(words.RECORD_REFUSED.format(place=place))
        return 6
    cases = bank.read_bank().cases
    if not 1 <= args.case <= len(cases):
        say(f"STOP: the bank holds cases 1 to {len(cases)}, not {args.case}")
        return 3
    scenario = cases[args.case - 1].scenario
    name = args.voice
    if name is None:
        name, why = choose_voice(json.loads(CAST.read_text(encoding="utf-8"))["voices"], scenario.get("patient") or {})
        if name is None:
            say(why)
            return 3
        say(words.VOICE_CHOSEN.format(voice=name, why=why))
    voice_file = Path(args.voices) / f"{name}.safetensors"
    if not voice_file.is_file():
        say(words.VOICE_NOT_SAVED.format(voice=name, folder=args.voices))
        return 3
    return scenario, name, voice_file


def cmd_standin(args, say: Callable | None = None, read_password: Callable = session.read_password,
                make_voice: Callable = Voice, make_app: Callable = session.App, open_door: Callable | None = None,
                make_ear: Callable = Ear) -> int:
    from openconsult.bench import cli
    say = say or cli.say
    say(words.PROTOTYPE)
    checked = _checks(args, say)
    if isinstance(checked, int):
        return checked
    scenario, name, voice_file = checked
    try:
        app = make_app(args.app)
    except session.Refused as refused:
        say(f"STOP: {refused}")
        return 2
    args.out = args.record                       # the door's record of calls goes beside the stand-in's own
    opened = (open_door or cli.open_arm)(args)
    if isinstance(opened, int):
        return opened
    door = opened[0]
    record = Record(Path(args.record))
    if not app.sign_in(read_password(app.base)):
        say(words.SIGN_IN_REFUSED)
        return 4
    say(words.SIGNED_IN)
    record.write("signed_in")
    voice = make_voice(Path(args.program), voice_file)
    sock = None
    try:
        info = voice.start()
        if info is None:
            say(f"STOP: {voice.worker.reason}")
            return 8
        say(words.VOICE_READY.format(seconds=info.get("load_s"), cores=info.get("cores")))
        record.write("voice", voice=name, **{k: info.get(k) for k in ("pocket_tts", "sha256", "voice_sha256", "rate", "load_s",
                                                                      "cores", "threads", "gated_open")})
        found = find(app, say, record)
        if found is None:
            return 0
        n, sock, first = found
        marked = bool(first.get("standin"))
        say(words.PLAYING.format(n=n, case=args.case, voice=name) if marked else words.NOT_MARKED.format(n=n))
        Standin(door, voice, scenario, record, args.case, name, say, make_ear=make_ear).follow(
            sock, first, session.BEAT_S, session.BEAT, silent=not marked)
        return 0
    except KeyboardInterrupt:
        voice.hush()
        say(words.STOPPED)
        return 130
    finally:
        if sock is not None:
            sock.close()
        voice.close()


def add_standin_commands(sub) -> None:
    p = sub.add_parser("standin-install")
    p.set_defaults(fn=cmd_standin_install)
    p.add_argument("--folder", required=True, help="the folder of the stand-in's voice program: not the repo, not a data folder")
    p = sub.add_parser("standin")
    p.set_defaults(fn=cmd_standin)
    p.add_argument("--app", required=True, help="the app's address on this computer, http://127.0.0.1:PORT")
    p.add_argument("--case", required=True, type=int, help="the case of the teaching bank, by its number")
    p.add_argument("--voices", required=True, help="the private folder of the cast's saved voices")
    p.add_argument("--program", required=True, help="the folder standin-install built")
    p.add_argument("--record", required=True, help="where its record goes: not the repo, not a data folder")
    p.add_argument("--kind", required=True, choices=KINDS, help="the engine of this computer")
    p.add_argument("--engine", required=True, help="the engine's address")
    p.add_argument("--model", help="the name the engine knows the model by")
    p.add_argument("--voice", help="a voice of the cast by its made name; with none, the draft rule picks one")
    p.set_defaults(digest=None, data_folder=None)
