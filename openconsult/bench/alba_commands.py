"""Alba's commands of openconsult-bench (spec 15.15, rulings 4 and 5; the
details of run 11a): alba-wire, the second proof of R6, one replay of a
banked recording at a time, without her or with her at one tail;
alba-wire-score, its marks from the stored results alone; and alba-fit,
the count of questions fit to speak on stored calls, read only. Results
go under --out or --write and never over a file; the recordings, the
scripts and the calls are read and never changed."""

from __future__ import annotations

import json
import re
from array import array
from pathlib import Path

from openconsult.alba.silence import FADE_S, HUSH_DB
from openconsult.alba.voice import WorkerVoice
from openconsult.alba import environment as voice_environment
from openconsult.bench import alba_fit
from openconsult.bench.speech import alba_wire, banked, replay, sound
from openconsult.bench.speech.arms import ARMS, door_for
from openconsult.bench.speech.commands import forbidden_for
from openconsult.bench.speech.reference import build
from openconsult.bench.speech.tables import find_script
from openconsult.bench.writer import Refused, ResultWriter

WIRE_ARMS = ("nemotron", "whisperx_pyannote")
TAIL_NAME = re.compile(r"^(?P<recording>.+)-tail(?P<tail>[0-9.]+)$")


def _recording(folder: Path, name: str, say):
    listed = banked.load_list(folder)
    recording = banked.named(listed, name)
    if recording.voice_only:
        say(f"STOP: {name} is a voice alone, learnt from and never replayed")
        return None, listed
    banked.check_file(recording)
    return recording, listed


def cmd_alba_wire(args) -> int:
    from openconsult.bench.cli import say
    folder, data = Path(args.recordings), Path(args.data_folder)
    try:
        recording, listed = _recording(folder, args.recording, say)
    except (banked.BadList, banked.NotListed, banked.RecordingChanged) as bad:
        say(f"STOP: the recording cannot be used: {bad}")
        return 3
    if recording is None:
        return 3
    try:
        writer = ResultWriter(Path(args.out), forbidden=forbidden_for(data, listed))
    except Refused as refused:
        say(f"STOP: {refused}")
        return 6
    arm = ARMS[args.arm]
    name = f"{recording.name}-without" if args.without else f"{recording.name}-tail{args.tail}"
    if writer.exists(arm.name, name):
        say(f"kept: {arm.name}/{name} has a result already; nothing is run again")
        return 0
    pcm = sound.read_wav(recording.path, recording.rate)
    extra = None
    if not args.without:
        if not args.spans:
            say("STOP: --tail needs --spans, the list written before the run")
            return 3
        spans = json.loads(Path(args.spans).read_text(encoding="utf-8"))["spans"]
        at_s = [float(s["at_s"]) for s in spans]
        if not voice_environment.installed(data):
            say(f"STOP: Alba's voice is not installed in {data}")
            return 7
        voice = WorkerVoice(data)
        voice.start()
        try:
            not_ready = voice.ready()
            if not_ready:
                say(f"STOP: {not_ready}")
                return 7
            her, numbers = alba_wire.counting_voice(voice.speak, recording.rate)
            stamp = voice.stamp
        finally:
            voice.close()
        sound_s = len(her) / recording.rate
        samples = array("h")
        samples.frombytes(pcm)
        mic = alba_wire.mixed(samples, recording.rate, at_s, her)
        kept, pcm, closed = alba_wire.silenced_both(mic, recording.rate, at_s, sound_s, float(args.tail), FADE_S, HUSH_DB)
        extra = {"tail_s": float(args.tail), "sound_s": round(sound_s, 3), "numbers": numbers, "voice": stamp,
                 "delay_s": alba_wire.MADE_DELAY_S, "made_tail_s": alba_wire.MADE_TAIL_S, "made_tail_db": alba_wire.MADE_TAIL_DB,
                 "fade_s": FADE_S, "hush_db": HUSH_DB,     # as the consultation: the recording keeps zeros, the choice hears the hush
                 "spans": closed, "not_zero": alba_wire.not_zero(kept, recording.rate, closed), "spans_file": str(args.spans)}
        say(f"her counting voice: {sound_s:.2f} s; {len(closed)} spans; samples not zero over them: {sum(extra['not_zero'])}")
    door = door_for(arm, data)
    try:
        result = replay.run(door, arm, recording, pcm)
    finally:
        door.close()
    if extra is not None:
        result["alba"] = extra
    path = writer.write(arm.name, name, result)
    say(f"written: {path}")
    return 5 if result["failure"] else 0


def cmd_alba_wire_score(args) -> int:
    from openconsult.bench.cli import say
    out, write = Path(args.out), Path(args.write)
    folder = Path(args.recordings)
    try:
        recording, _ = _recording(folder, args.recording, say)
    except (banked.BadList, banked.NotListed, banked.RecordingChanged) as bad:
        say(f"STOP: the recording cannot be used: {bad}")
        return 3
    if recording is None:
        return 3
    script = find_script(recording, [Path(s) for s in args.scripts])
    reference = build(script, recording.last_speech, recording.read_differently)
    marks = {}
    for arm in WIRE_ARMS:
        results = out / "results" / arm
        without = results / f"{recording.name}-without.json"
        if not without.is_file():
            continue
        base = json.loads(without.read_text(encoding="utf-8"))
        for path in sorted(results.glob(f"{recording.name}-tail*.json")):
            found = TAIL_NAME.match(path.stem)
            if found:
                marks[f"{arm} tail {found['tail']} s"] = alba_wire.score(base, json.loads(path.read_text(encoding="utf-8")), reference)
    if not marks:
        say("STOP: no pair of results to score")
        return 3
    write.mkdir(parents=True, exist_ok=True)
    target = write / "wire.json"
    if target.exists():
        say(f"STOP: {target} is there already; nothing is written over")
        return 6
    target.write_text(json.dumps(marks, indent=1), encoding="utf-8")
    say(f"written: {target}")
    for name, found in marks.items():
        say(f"{name}: " + "; ".join(f"{k}: {'pass' if v else 'FAIL'}" for k, v in found["passed"].items()))
    return 0 if all(all(m["passed"].values()) for m in marks.values()) else 5


def cmd_alba_fit(args) -> int:
    from openconsult.bench.cli import say
    write = Path(args.write)
    target = write / "fit.json"
    if target.exists():
        say(f"STOP: {target} is there already; nothing is written over")
        return 6
    counted = {}
    for path in args.calls:
        counted[str(path)] = alba_fit.count(alba_fit.replies_of(Path(path)))
        c = counted[str(path)]
        say(f"{path}: {c['replies']} replies, {c['questions']} questions, {c['distinct']} distinct, {c['fit']} fit; "
            + "; ".join(f"{r} {n}" for r, n in c["by_rule"].items()))
    write.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(counted, indent=1, ensure_ascii=False), encoding="utf-8")
    say(f"written: {target} (with examples: private)")
    return 0


def add_alba_commands(sub) -> None:
    p = sub.add_parser("alba-wire")
    p.set_defaults(fn=cmd_alba_wire)
    p.add_argument("--recordings", required=True, help="the folder holding recordings.json and the recordings")
    p.add_argument("--recording", required=True, help="the recording to replay, by name")
    p.add_argument("--arm", required=True, choices=WIRE_ARMS, help="the speech choice to feed")
    p.add_argument("--data-folder", required=True, help="the data folder whose environments run the choice and Alba's voice")
    p.add_argument("--out", required=True, help="the results folder: not the repo, not a data folder, not where recordings are kept")
    which = p.add_mutually_exclusive_group(required=True)
    which.add_argument("--without", action="store_true", help="the replay without Alba")
    which.add_argument("--tail", help="the replay with Alba at the spans, with this tail in seconds")
    p.add_argument("--spans", help="the fixed list of spans, written before the run (needed with --tail)")
    p = sub.add_parser("alba-wire-score")
    p.set_defaults(fn=cmd_alba_wire_score)
    p.add_argument("--out", required=True, help="the results folder of alba-wire")
    p.add_argument("--recordings", required=True, help="the folder holding recordings.json and the recordings")
    p.add_argument("--recording", required=True, help="the recording replayed")
    p.add_argument("--scripts", action="append", required=True, help="a folder of scripts; may be given more than once")
    p.add_argument("--write", required=True, help="where wire.json goes; never written over")
    p = sub.add_parser("alba-fit")
    p.set_defaults(fn=cmd_alba_fit)
    p.add_argument("--calls", nargs="+", required=True, help="a calls.db of a bench, opened read only")
    p.add_argument("--write", required=True, help="where fit.json goes, with examples; private; never written over")
