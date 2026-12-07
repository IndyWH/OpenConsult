"""The stand-in's commands of openconsult-bench (spec 15.15, rulings 33, 36,
39 and 40; the details of run 11b): standin-install builds its voice
program into a folder given by its path."""

from __future__ import annotations

from pathlib import Path
from typing import Callable

from openconsult.bench.standin import install


def cmd_standin_install(args, say: Callable | None = None) -> int:
    from openconsult.bench.cli import say as bench_say
    return install.install(Path(args.folder), say or bench_say)


def add_standin_commands(sub) -> None:
    p = sub.add_parser("standin-install")
    p.set_defaults(fn=cmd_standin_install)
    p.add_argument("--folder", required=True, help="the folder of the stand-in's voice program: not the repo, not a data folder")
