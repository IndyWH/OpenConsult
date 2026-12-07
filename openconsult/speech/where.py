"""Where a speech choice of this computer runs (spec 15.15, ruling 35): each
local worker says in its ready frame whether it runs on the graphics card
(cuda) or the processor (cpu), and the app knows it from the first time the
worker is ready. On a machine where the app counted on a card, a local
worker on the processor means the card could not be used, and the owner's
sentence is shown where the doctor is looking. A machine whose card the
driver's tool could not read counts as one with a card: that is what a
driver changed under a running engine looks like. A machine with no card
and a Mac never show it, and a cloud choice runs nowhere here."""

from __future__ import annotations

from openconsult import words

CARD_CASES = frozenset({"suitable", "smaller", "unreadable"})


def on_processor(case: str | None, door) -> bool:
    """A local choice's worker, ready, said cpu on a machine with a card."""
    if door is None or case not in CARD_CASES or not getattr(door.choice, "environment", None):
        return False
    return (getattr(door, "ready_info", None) or {}).get("device") == "cpu"


def sentence(case: str | None, doors) -> str | None:
    """The owner's sentence when any of these doors runs on the processor, else None."""
    return words.TRANSCRIBING_ON_PROCESSOR if any(on_processor(case, door) for door in doors) else None
