"""The public report's two commands of openconsult-bench (spec 15.8, ruling
26): export and figures, in their own module beside the bench's command
line, which hands them its common pieces."""

from __future__ import annotations

import json
from pathlib import Path

from openconsult.bench import export, figures
from openconsult.bench.writer import Refused, ResultWriter
from openconsult.settings import paths


def cmd_export(args) -> int:
    """The public form: the cases, or one arm (spec 15.8)."""
    from openconsult.bench.cli import REPO, say
    public = Path(args.public)
    try:
        ResultWriter(public, forbidden=(REPO, paths.default_data_folder()))   # never straight into the repo
        if args.arm:
            facts = dict(item.split("=", 1) for item in args.fact or [])
            steps = export.steps_of(Path(args.steps), args.arm) if args.steps else None
            files = export.arm_files(args.arm, Path(args.out), Path(args.card) if args.card else None, facts, steps)
            what = f"{args.arm}: {json.loads(files[f'arms/{args.arm}/arm.json'])['calls']} replies"
        else:
            files = export.case_files(Path(args.cases))
            what = f"the cases: {len(files) - 1} files and their list"
        total = export.publish(public, files)
    except Refused as refused:
        say(f"STOP: {refused}")
        return 6
    say(f"exported {what}, {sum(len(d) for d in files.values())} bytes; the public folder is now {total} bytes")
    return 0


def cmd_figures(args) -> int:
    """The figures of the public report, by the rules of 7 Oct (spec 15.8,
    ruling 26): from the public folder alone, or from the private result
    folders with the same rounds file. Prints them; writes only with --out,
    and never over a file that exists."""
    from openconsult.bench.cli import say
    try:
        if args.public:
            rounds = figures.read_rounds(Path(args.public) / "rounds.json")
            arms = figures.public_arms(Path(args.public), rounds)
        else:
            rounds = figures.read_rounds(Path(args.rounds))
            arms = {name: figures.private_arm(Path(folder)) for name, folder in (item.split("=", 1) for item in args.arm)}
        found = figures.figures(rounds, arms)
        if args.out:
            figures.write(Path(args.out), found)
    except (figures.FiguresRefused, Refused) as refused:
        say(f"STOP: {refused}")
        return 7
    print(figures.as_markdown(found), end="")
    return 0


def add_report_commands(sub, command) -> None:
    """The two parsers; command(name, fn, out) is the bench's own helper for a command with --out."""
    p = command("figures", cmd_figures, out=False)
    p.add_argument("--public", help="the public folder: its rounds.json and the replies of its arms")
    p.add_argument("--rounds", help="the rounds file, when the arms are private result folders")
    p.add_argument("--arm", action="append", help="NAME=FOLDER, a private result folder for each arm the rounds file names")
    p = command("export", cmd_export, out=False)
    p.add_argument("--public", required=True, help="the public folder to write")
    p.add_argument("--cases", help="the private folder of cases, to publish the cases")
    p.add_argument("--arm", help="the public name of the arm in --out, to publish an arm")
    p.add_argument("--card", help="the sampler's file")
    p.add_argument("--steps", help="the steps file: the card is taken over the arm's own steps")
    p.add_argument("--fact", action="append", help="KEY=VALUE, a measured fact to keep with the arm")


def check_report_args(parser, args) -> None:
    """What the parser cannot say by itself of the two commands; parser.error stops as before."""
    if args.command == "figures" and bool(args.public) == bool(args.rounds and args.arm):
        parser.error("figures needs --public, or --rounds with --arm")
    if args.command == "export" and bool(args.arm) == bool(args.cases):
        parser.error("export needs --cases, or --arm with --out")
    if args.command == "export" and args.arm and not args.out:
        parser.error("export --arm needs --out")
