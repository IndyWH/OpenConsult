"""The fixed questions of Alba's history (15.16, ruling 32): after the problem and the areas it needs come the routine
round, the patient's own worries and one last open question, the owner's words from a file of their own beside the
lists, asked by code. No call writes them and no check refuses them."""

from __future__ import annotations

import json
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from openconsult.alba import words

FILE = Path(__file__).parent / "lists" / "alba_fixed.json"
ROUND, WORRIES, LAST = "round", "worries", "last"
FIXED = "fixed"                   # the kind of a fixed pair: neither open nor closed was due


@dataclass(frozen=True)
class Question:
    id: str
    part: str                     # round, worries or last
    area: str                     # the area it is filed under
    at_every_length: bool         # asked in the short round too
    question: str


@lru_cache(maxsize=None)
def _file() -> dict:
    return json.loads(FILE.read_text(encoding="utf-8"))


@lru_cache(maxsize=None)
def every_question() -> tuple[Question, ...]:
    return tuple(Question(**row) for row in _file()["questions"])


def asked_at(minutes: int) -> list[Question]:
    """The set of one consultation in the file's order: the short round at the times the file names, else every one."""
    short = minutes in _file()["short_round_at_minutes"]
    return [found for found in every_question() if found.at_every_length or not short]


def areas(minutes: int) -> tuple[str, ...]:
    """The areas one consultation's own set holds: no area call opens them there (rulings 32 and 33)."""
    return tuple(dict.fromkeys(found.area for found in asked_at(minutes)))


def signpost(found: Question) -> str | None:
    """What is said before the first question asked of a part: the last open question has none."""
    return {ROUND: _file()["round_signpost"], WORRIES: words.signpost(found.area)}.get(found.part)


def part_of(name: str) -> str:
    return next(found.part for found in every_question() if found.id == name)
