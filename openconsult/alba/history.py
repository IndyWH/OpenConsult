"""The turn of Alba's history, the parts that need no sound and no page (spec
9.2, 9.7 and 9.8; 15.16, rulings 2, 3 and 16, and the details of run 12b).
Code keeps the areas, the kind of question due, the time line, the pairs,
the questions she may not ask and every way her history ends; the models
choose the areas and write the questions, and the checks of questions.py
judge each one.

The object never reads the machine's clock: every moment is given to it,
in seconds from the invitation, so a test and the bench can drive it. The
sign, the acknowledgement, the alarm's wait and every page are run 12c's."""

from __future__ import annotations

import math
from dataclasses import dataclass, field

from openconsult.alba import questions, words

# Alba's share of the intended time (9.8; D39), the owner's ruling of 4 Oct. The control in Settings is run 12c's.
ALBA_SHARE = 0.75
# Drafts of run 12b, each named in the gate file's table of thresholds:
CLOSED_UNDER = 0.2            # closed questions only, even first in an area, under a fifth of her share left (ruling 2)
FIRST_GUESS_S = 36.0          # the seconds of a pair before any is measured: 10 questions in 6 minutes (ruling 27)
FAILURES_PER_SLOT = 2         # a ceiling: the second failed try closes the area (9.2, step 4; ruling 23)
HOLDS_PER_SLOT = 3            # a ceiling: so many holds in one slot close the area, so nothing goes round without end
AREA_FAILURES = 2             # a ceiling: the area call failing twice hands over
ALLOWANCE_WHEN_USED = 2       # an area opened once her share counts as used (rulings 24 and 28)
# The owner's bound on the questions she speaks in an area (ruling 24).
BOUND_PRESENTING, BOUND_OTHER = 6, 4

OPEN, CLOSED = "open", "closed"
FINISHED, WALL, AREA_FAILED = "finished", "wall", "area_failed"
# How an area closed, kept for the doctor and the bench.
NOTHING_MORE, TWO_FAILED, THREE_HOLDS, BOUND = "nothing_more", "two_failed", "three_holds", "bound"
PRESENTING = "The presenting problem in detail"


@dataclass
class Pair:
    n: int
    question: str
    area: str
    kind: str
    signpost: str | None          # the signpost spoken with it, the first question of an area
    asked_at_s: float
    answer: str | None = None     # None: no answer was written
    answered_at_s: float | None = None

    @property
    def seconds(self) -> float | None:
        return None if self.answered_at_s is None else self.answered_at_s - self.asked_at_s


@dataclass
class Attempt:
    """One question the question call wrote, and what became of it."""
    question: str | None
    area: str
    kind: str
    slot: int
    try_n: int
    outcome: str                  # spoken, held, refused, failed (the call), dropped (an alarm paused her), nothing_more
    reason: str | None = None
    checks: dict = field(default_factory=dict)


class History:
    def __init__(self, intended_minutes: int, share: float = ALBA_SHARE):
        self.intended_s = intended_minutes * 60.0
        self.share_s = self.intended_s * share
        self.story: str | None = None
        self.chosen: list[list[str]] = []        # each area call's list, as it came, in order
        self.to_come: list[str] = []
        self.covered: list[tuple[str, bool]] = []    # (area, opened)
        self.closed_how: dict[str, str] = {}      # area: how it closed
        self.allowance: dict[str, int] = {}       # area: the questions she may speak in it, set when it is opened
        self.pairs: list[Pair] = []
        self.barred: list[str] = []              # refused and held questions, the whole history
        self.held: list[str] = []
        self.attempts: list[Attempt] = []
        self.listed: list[str] = []              # every name the panel has listed so far (guard two)
        self.newest: list[str] = []              # the newest assessment's names
        self.considered: list[str] = []          # and its questions to ask, shown to her question call alone
        self.slot = 0
        self.slot_failures = 0
        self.slot_holds = 0
        self.area_failures = 0
        self.ended: str | None = None
        self.ended_at_s: float | None = None
        self.ended_after_share = False

    # ------------------------------------------------------------ the areas

    @property
    def current(self) -> str | None:
        done = {area for area, _ in self.covered}
        return next((area for area in self.to_come if area not in done), None)

    def is_covered(self, area: str) -> bool:
        return any(done == area for done, _ in self.covered)

    def opened(self, area: str) -> bool:
        return any(pair.area == area for pair in self.pairs)

    def choose(self, areas: list[str]) -> list[str]:
        """An area call's list: an area already covered is dropped and the rest stand, in order (9.7, 4). The new
        list replaces what was to come. Returns the areas dropped."""
        areas = [area for area in areas if area in words.AREAS]
        self.chosen.append(list(areas))
        dropped = [area for area in areas if self.is_covered(area)]
        kept: list[str] = []
        for area in areas:
            if not self.is_covered(area) and area not in kept:
                kept.append(area)
        self.to_come = kept
        self.area_failures = 0          # the ceiling counts the failures of one asking
        self._new_slot()
        return dropped

    def begin(self) -> None:
        """After the first story and its pass her first area is the presenting problem, opened by code with no area
        call (ruling 25); the area call is first made when it closes."""
        self.to_come = [PRESENTING]
        self._new_slot()

    def close_area(self, how: str) -> None:
        area = self.current
        if area is not None:
            self.covered.append((area, self.opened(area)))
            self.closed_how[area] = how
        self._new_slot()

    def not_reached(self) -> list[str]:
        return [area for area in self.to_come if not self.is_covered(area) and not self.opened(area)]

    # -------------------------------------------------------------- the time

    def left_s(self, now_s: float) -> float:
        return self.share_s - now_s

    def share_used(self, now_s: float) -> bool:
        return self.left_s(now_s) <= 0

    def at_wall(self, now_s: float) -> bool:
        """The whole intended time is the wall (9.8; D42)."""
        return now_s >= self.intended_s

    def pair_seconds(self) -> float:
        done = [pair.seconds for pair in self.pairs if pair.seconds is not None]
        return sum(done) / len(done) if done else FIRST_GUESS_S

    def questions_allowed(self, now_s: float) -> int:
        """The questions her time still allows: the seconds left of her share over the mean seconds of a pair."""
        return math.floor(max(0.0, self.left_s(now_s)) / self.pair_seconds())

    def time_counts_used(self, now_s: float) -> bool:
        """For the area call and the allowance, her share counts as used once fewer than 2 questions are allowed (ruling 28)."""
        return self.share_used(now_s) or self.questions_allowed(now_s) < 2

    def areas_allowed(self, now_s: float) -> int:
        """The areas her time still allows, told to the area call: the questions over 4, rounded down; 1 if that is 0
        while 2 or more questions are allowed (ruling 28)."""
        questions = self.questions_allowed(now_s)
        return questions // BOUND_OTHER or (1 if questions >= 2 else 0)

    def allowance_at(self, area: str, now_s: float) -> int:
        """Ruling 28: an area opened has its full bound (ruling 24), or the questions her time still allows when that
        is less; 2 once her share counts as used."""
        if self.time_counts_used(now_s):
            return ALLOWANCE_WHEN_USED
        return min(BOUND_PRESENTING if area == PRESENTING else BOUND_OTHER, self.questions_allowed(now_s))

    def bound_reached(self) -> bool:
        """Only a question she spoke counts toward the bound: not one refused, held or dropped by an alarm."""
        area = self.current
        return area in self.allowance and sum(1 for pair in self.pairs if pair.area == area) >= self.allowance[area]

    def kind_due(self, now_s: float) -> str:
        """Open first in each area, then closed (ruling 2); closed only under a fifth of her share left."""
        if self.left_s(now_s) < CLOSED_UNDER * self.share_s:
            return CLOSED
        return CLOSED if self.opened(self.current or "") else OPEN

    # ---------------------------------------------------------- a question

    def signpost(self) -> str | None:
        """Spoken with the first question of each area, the first area too (9.7, 5)."""
        area = self.current
        return None if area is None or self.opened(area) else words.signpost(area)

    def judge(self, question) -> questions.Verdict:
        return questions.check(question, self.current or "", self.newest, self.listed,
                               [pair.question for pair in self.pairs])

    def assessed(self, names, to_ask=None) -> None:
        """The newest assessment's names: the conditions of the next calls, rule four's, and guard two's list; and its
        questions to ask, in its own order. None is an assessment that failed: the one before still stands."""
        self.newest = [str(name) for name in names if name]
        if to_ask is not None:
            self.considered = [str(question) for question in to_ask]
        for name in self.newest:
            if name not in self.listed:
                self.listed.append(name)

    def attempt(self, question, outcome: str, kind: str, verdict: questions.Verdict | None = None) -> Attempt:
        """Keeps what became of one question; a refusal or a failed call is a failed try of the slot, a hold is not
        (rulings 3 and 18), and both a refused and a held question join the questions Alba may not ask."""
        try_n = 1 + sum(1 for earlier in self.attempts if earlier.slot == self.slot)
        self.slot_failures += outcome in ("refused", "failed")
        self.slot_holds += outcome == "held"
        if outcome in ("refused", "held") and isinstance(question, str) and question not in self.barred:
            self.barred.append(question)
        if outcome == "held" and question not in self.held:
            self.held.append(question)
        found = Attempt(question if isinstance(question, str) else None, self.current or "", kind, self.slot, try_n,
                        outcome, verdict.reason if verdict else None, dict(verdict.checks) if verdict else {})
        self.attempts.append(found)
        return found

    def slot_failed_out(self) -> bool:
        return self.slot_failures >= FAILURES_PER_SLOT

    def slot_held_out(self) -> bool:
        return self.slot_holds >= HOLDS_PER_SLOT

    def speak(self, question: str, kind: str, now_s: float, verdict: questions.Verdict | None = None) -> Pair:
        """She speaks the question, with the signpost when it opens an area; the pair waits for its answer."""
        pair = Pair(len(self.pairs) + 1, question, self.current or "", kind, self.signpost(), now_s)
        if pair.area not in self.allowance:                 # the moment the area is opened
            self.allowance[pair.area] = self.allowance_at(pair.area, now_s)
        self.attempt(question, "spoken", kind, verdict)
        self.pairs.append(pair)
        self._new_slot()
        return pair

    def answered(self, answer: str | None, now_s: float) -> None:
        pair = self.pairs[-1]
        pair.answer = answer if answer and answer.strip() else None
        pair.answered_at_s = now_s

    def _new_slot(self) -> None:
        self.slot += 1
        self.slot_failures = self.slot_holds = 0

    # ---------------------------------------------------------------- the end

    def area_failed(self) -> bool:
        self.area_failures += 1
        return self.area_failures >= AREA_FAILURES

    def end(self, reason: str, now_s: float) -> None:
        if self.ended is None:
            self.ended, self.ended_at_s = reason, now_s
            self.ended_after_share = self.share_used(now_s)

    def hand_over(self, doctor: str) -> str:
        return words.hand_over(doctor)

    def for_the_doctor(self) -> dict:
        """What the doctor is shown at the hand-over: nothing is skipped silently (9.8; D41)."""
        return {"ended": self.ended, "ending": words.ENDINGS.get(self.ended or "", ""),
                "after_share": self.ended_after_share, "not_reached": self.not_reached(), "held": list(self.held),
                "no_answer": [pair.question for pair in self.pairs if pair.answer is None]}
