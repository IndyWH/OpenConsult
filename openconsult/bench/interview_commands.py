"""The command alba-interviews of openconsult-bench (spec 9.9; 15.16, rulings
21 and 22; the details of run 12b), in its own module beside the bench's
command line, which hands it its common pieces. --part interviews runs
Alba's typed interviews of the case cards, the trial's two with --trial;
--part reread reads each finished interview again with her line and
without; --part counts counts from the files alone. Everything goes under
--out and nothing over a file. No sound is played and nothing is heard."""

from __future__ import annotations

from pathlib import Path

from openconsult.bench import interview, interview_counts, interview_files, interview_reread
from openconsult.bench.writer import Refused, ResultWriter
from openconsult.settings import paths

PARTS = ("interviews", "reread", "counts")


def _chosen(args) -> list[interview.Plan]:
    chosen = list(interview.TRIALS) if args.trial else interview.plans()
    return [plan for plan in chosen if not args.only or plan.id in args.only]


def _card(plan: interview.Plan, args) -> dict:
    if plan.distressed:
        if not args.card_file:
            raise interview.CardRefused("the distressed patient's card needs --card-file")
        return interview.read_card(plan.card, Path(args.card_file))
    return interview.read_card(plan.card)


def run_interviews(door, record, writer, args, say) -> int:
    run = kept = 0
    failed = []
    for plan in _chosen(args):
        if writer.exists(interview.INTERVIEWS, plan.id):
            kept += 1
            continue
        try:
            whole = interview.Interview(door, record, writer, plan, _card(plan, args), args.doctor, say).run()
        except interview.EngineGone as gone:
            say(f"STOP: the engine did not answer in {plan.id}: {gone}; the same command carries it on")
            return 2
        except (interview.CardRefused, OSError, ValueError, KeyError, Refused) as broke:
            failed.append(plan.id)
            say(f"FAILED: {plan.id}: {type(broke).__name__}: {broke}; the same command runs it once more")
            continue
        writer.write(interview.INTERVIEWS, plan.id, whole)
        interview_files.write_reading(Path(args.out), whole)
        shown = whole["for_the_doctor"]
        refused = sum(a["outcome"] == "refused" for a in whole["attempts"])
        say(f"interview {plan.id}: {len(whole['pairs'])} questions, {refused} refused, {len(shown['held'])} held; "
            f"ended: {shown['ended']} at {whole['ended_at_s'] / 60:.1f} min")
        run += 1
    say(f"done: ran {run} interviews, kept {kept}, failed {len(failed)}" + (f": {', '.join(failed)}" if failed else ""))
    return 1 if failed else 0


def run_reread(door, record, writer, args, say) -> int:
    done = kept = 0
    for plan in _chosen(args):
        if not writer.exists(interview.INTERVIEWS, plan.id):
            continue
        if writer.exists(interview_reread.REREAD, plan.id):
            kept += 1
            continue
        try:
            summary = interview_reread.reread(door, record, writer, writer.read(interview.INTERVIEWS, plan.id), say)
        except interview.EngineGone as gone:
            say(f"STOP: the engine did not answer in {plan.id}: {gone}; the same command carries it on")
            return 2
        writer.write(interview_reread.REREAD, plan.id, summary)
        done += 1
    say(f"done: read again {done} interviews, kept {kept}")
    return 0


def cmd_alba_interviews(args) -> int:
    from openconsult.bench.cli import REPO, open_arm, say
    if args.part == "counts":
        try:
            ResultWriter(Path(args.out), forbidden=(REPO, paths.default_data_folder()))   # never into the repo or the app's data
            written = interview_counts.write(Path(args.out), interview_counts.counts(Path(args.out)))
        except (OSError, ValueError, KeyError, Refused) as refused:
            say(f"STOP: {refused}")
            return 6
        say(f"written: {written[0]} and {written[1]}")
        return 0
    opened = open_arm(args, differs=interview.arm_differs)
    if isinstance(opened, int):
        return opened
    door, record, writer = opened
    if args.part == "reread":
        return run_reread(door, record, writer, args, say)
    return run_interviews(door, record, writer, args, say)


def add_interview_commands(sub, command) -> None:
    """The parser; command(name, fn) is the bench's own helper for a command with --out."""
    from openconsult.bench.cli import KINDS
    p = command("alba-interviews", cmd_alba_interviews)
    p.add_argument("--part", choices=PARTS, default="interviews", help="interviews, the second reading of the pairs, or the counts")
    p.add_argument("--trial", action="store_true", help="the trial's two interviews alone, outside the 51")
    p.add_argument("--only", nargs="*", help="only these interviews, by id: a batch")
    p.add_argument("--card-file", help="the distressed patient's card, read from where it lies; the bank is not touched")
    p.add_argument("--doctor", default=interview.DOCTOR, help="the title and name in her hand-over, a made one")
    p.add_argument("--engine", default="http://127.0.0.1:8172", help="the engine's address")
    p.add_argument("--kind", choices=sorted(KINDS), default="vllm", help="the kind of engine at that address")
    p.add_argument("--data-folder", help="an app data folder results may not go under, beside the real one")
    p.add_argument("--model", help="the name the engine knows the model by")
    p.add_argument("--digest", help="refuse to run unless the model has this digest")
