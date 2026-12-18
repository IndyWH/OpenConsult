"""The bench's own lists (15.16, ruling 22): doctor_words.txt, Cowork's list of
doctor's words, the owner's file byte for byte. Only the count of the
interview bench reads it; no code of the app does."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

FOLDER = Path(__file__).parent


@lru_cache(maxsize=None)
def doctor_words() -> tuple[str, ...]:
    text = (FOLDER / "doctor_words.txt").read_text(encoding="utf-8")
    return tuple(line.strip() for line in text.splitlines() if line.strip())
