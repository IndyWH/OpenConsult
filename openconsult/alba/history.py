"""The turn of Alba's history, the parts that need no sound and no page (spec
9.2, 9.7 and 9.8; 15.16, rulings 2, 3 and 16, and the details of run 12b).
Code keeps the areas, the kind of question due, the time line, the pairs,
the questions she may not ask and every way her history ends; the models
choose the areas and write the questions, and the checks of questions.py
judge each one.

Her history has five parts in this order (ruling 32): the problem, the
areas it needs, and then the fixed questions of fixed.py, which code asks:
the routine round, the patient's own worries and one last open question.
The problem itself has two: what she asks of it first, and then its red
flags, when the red-flag call lists any (ruling 37).

The object never reads the machine's clock: every moment is given to it,
in seconds from the invitation, so a test and the bench can drive it. The
sign, the acknowledgement, the alarm's wait and every page are run 12c's."""

from __future__ import annotations

import math
from dataclasses import dataclass, field

from openconsult.alba import fixed, questions, words

# Alba's share of the intended time (9.8; D39), the owner's ruling of 4 Oct. The control in Settings is run 12c's.
ALBA_SHARE = 0.75
# Drafts of run 12b, each named in the gate file's table of thresholds:
CLOSED_UNDER = 0.2            # closed questions only, even first in an area, under a fifth of her share left (ruling 2)
FIRST_GUESS_S = 36.0          # the seconds of a pair before any is measured: 10 questions in 6 minutes (ruling 27)
FAILURES_PER_SLOT = 2         # a ceiling: the second failed try closes the area (9.2, step 4; ruling 23)
HOLDS_PER_SLOT = 3            # a ceiling: so many holds in one slot close the area, so nothing goes round without end
AREA_FAILURES = 2             # a ceiling: the area call failing twice hands over
ALLOWANCE_WHEN_USED = 2       # an area opened once her share counts as used (rulings 24 and 28)
WORDS_PER_S = 2.5             # spoken words, both speakers: the made clock of the bench, and the signposts kept back
# The owner's bound on the questions she speaks in an area (ruling 24).
BOUND_PRESENTING, BOUND_OTHER = 6, 4
BOUND_SECOND = 4              # and in the second part of the presenting problem, its red flags (ruling 37)

OPEN, CLOSED = "open", "closed"
FINISHED, WALL, AREA_FAILED = "finished", "wall", "area_failed"
# How an area closed, kept for the doctor and the bench.
NOTHING_MORE, TWO_FAILED, THREE_HOLDS, BOUND = "nothing_more", "two_failed", "three_holds", "bound"
PRESENTING = "The presenting problem in detail"


def seconds_of(text: str | None) -> float:
    return len((text or "").split()) / WORDS_PER_S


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
    fixed: str | None = None      # the id of a fixed question, None for one a call wrote (ruling 32)
    second: bool = False          # spoken in the second part of the presenting problem (ruling 37)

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
    taken_after: str | None = None    # held or nothing_more: code took it from the red-flag list after such a reply (ruling 73)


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
        self.stops: list[dict] = []              # each question both checks say was answered, with their reasonings
        self.listed: list[str] = []              # every name the panel has listed so far (guard two)
        self.newest: list[str] = []              # the newest assessment's names
        self.considered: list[str] = []          # and its questions to ask, shown to her question call alone
        self.flags_asked = False                 # the red-flag call is made once in a history (ruling 36)
        self.flags: list[str] | None = None      # its list, None when it was not made or failed
        self.second_begun = False                # the second part of the presenting problem (ruling 37)
        self.first_ended: str | None = None      # how its first part ended; how the area closed is in closed_how
        self.second_allowance: int | None = None
        self.cleared: list[dict] = []            # each listed question both checks called answered, once (ruling 41)
        self.checked_on: dict[str, int] = {}     # a listed question not found answered: the answers it was read with
        self.second_cleared = False              # the red-flag list cleared to nothing: no second part, counted apart
        self.fixed_to_ask = fixed.asked_at(intended_minutes)     # parts 3 to 5, those still to ask (ruling 32)
        self.fixed_areas = fixed.areas(intended_minutes)         # and the areas they hold, the model's no longer
        self.fixed_begun = False
        self.ending = FINISHED                   # how parts 1 and 2 ended, kept while the fixed questions are asked
        self.left_out: list[dict] = []           # the fixed questions she had asked already, each with the reason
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
        """Covered, or an area this consultation's fixed questions hold: the area call is told both as covered (rulings
        32 and 33)."""
        return area in self.told_covered()

    def told_covered(self) -> list[str]:
        return [area for area, _ in self.covered] + list(self.fixed_areas)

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

    def own_share_s(self) -> float:
        """Her share for the problem and its areas: the whole less the seconds kept back for the fixed questions still
        to ask, each the mean seconds of a pair, and for the signposts of their parts still to say (ruling 32)."""
        to_say = {found.part: fixed.signpost(found) for found in self.fixed_to_ask if not self._part_begun(found.part)}
        kept_back = len(self.fixed_to_ask) * self.pair_seconds() + sum(map(seconds_of, to_say.values()))
        return self.share_s - kept_back

    def left_s(self, now_s: float) -> float:
        return self.own_share_s() - now_s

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
        is less; 2 once her share counts as used. The second part of the presenting problem is reckoned the same way."""
        if self.time_counts_used(now_s):
            return ALLOWANCE_WHEN_USED
        bound = BOUND_SECOND if self.in_second() else BOUND_PRESENTING if area == PRESENTING else BOUND_OTHER
        return min(bound, self.questions_allowed(now_s))

    def bound_reached(self) -> bool:
        """Only a question she spoke counts toward the bound: not one refused, held or dropped by an alarm."""
        if self.in_second():
            return self.second_allowance is not None and sum(pair.second for pair in self.pairs) >= self.second_allowance
        area = self.current
        return area in self.allowance and sum(1 for pair in self.pairs if pair.area == area) >= self.allowance[area]

    def kind_due(self, now_s: float) -> str:
        """Open first in each area, then closed (ruling 2); closed only under a fifth of her share left, and for the red
        flags of the second part (ruling 37)."""
        if self.in_second() or self.left_s(now_s) < CLOSED_UNDER * self.own_share_s():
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

    def attempt(self, question, outcome: str, kind: str, verdict: questions.Verdict | None = None,
                taken_after: str | None = None) -> Attempt:
        """Keeps what became of one question; a refusal or a failed call is a failed try of the slot, a hold is not
        (rulings 3 and 18), and both a refused and a held question join the questions Alba may not ask. A question code
        took from the list is no try of hers, and the hold code takes one after counts toward no ceiling (ruling 73)."""
        try_n = (taken_after is None) + sum(1 for earlier in self.attempts
                                            if earlier.slot == self.slot and earlier.taken_after is None)
        self.slot_failures += outcome in ("refused", "failed") and taken_after is None
        self.slot_holds += outcome == "held" and self.next_flag() is None
        if outcome in ("refused", "held") and isinstance(question, str) and question not in self.barred:
            self.barred.append(question)
        if outcome == "held" and question not in self.held:
            self.held.append(question)
        found = Attempt(question if isinstance(question, str) else None, self.current or "", kind, self.slot, try_n,
                        outcome, verdict.reason if verdict else None, dict(verdict.checks) if verdict else {}, taken_after)
        self.attempts.append(found)
        return found

    def stopped(self, question: str, kind: str, verdict: questions.Verdict, first: str, second: str,
                taken_after: str | None = None) -> None:
        """Both checks say the patient has answered this question already (ruling 39): a refusal with its own reason, so a
        failed try of the slot and a question she may not ask; and it is written down, so nothing goes silently."""
        self.stops.append({"area": self.current or "", "place": len(self.pairs) + 1, "question": question,
                           "first": first, "second": second})
        self.attempt(question, "refused", kind, questions.Verdict(False, questions.ALREADY_ANSWERED, verdict.checks),
                     taken_after)

    def slot_failed_out(self) -> bool:
        return self.slot_failures >= FAILURES_PER_SLOT

    def slot_held_out(self) -> bool:
        return self.slot_holds >= HOLDS_PER_SLOT

    def speak(self, question: str, kind: str, now_s: float, verdict: questions.Verdict | None = None,
              taken_after: str | None = None) -> Pair:
        """She speaks the question, with the signpost when it opens an area; the pair waits for its answer."""
        pair = Pair(len(self.pairs) + 1, question, self.current or "", kind, self.signpost(), now_s, second=self.in_second())
        if pair.second:
            if self.second_allowance is None:               # the moment the second part's first question is spoken
                self.second_allowance = self.allowance_at(pair.area, now_s)
        elif pair.area not in self.allowance:               # the moment the area is opened
            self.allowance[pair.area] = self.allowance_at(pair.area, now_s)
        self.attempt(question, "spoken", kind, verdict, taken_after)
        self.pairs.append(pair)
        self._new_slot()
        return pair

    def flagged(self, questions: list[str] | None) -> None:
        """The red-flag call's list as its reply gives it, or None when it failed: no list, and her history goes on."""
        self.flags_asked, self.flags = True, None if questions is None else list(questions)

    # ------------------------------------- the two parts of the presenting problem

    def in_first(self) -> bool:
        """The presenting problem stands open and its red-flag call is still to come, when this first part ends."""
        return self.current == PRESENTING and not self.flags_asked

    def in_second(self) -> bool:
        return self.second_begun and self.current == PRESENTING

    def first_part_ended(self, how: str, questions: list[str] | None) -> bool:
        """Ruling 37: with a red flag on the list she stays in the area for a second part, and True is given back; with
        none, or with no list, the area closes as its first part ended. The list goes as the checks cleared it, and a
        list cleared to nothing is counted apart (ruling 41)."""
        self.flagged(questions)
        self.first_ended = how
        if not [question for question in self.flags or [] if not self.is_cleared(question)]:
            self.second_cleared = bool(self.flags)
            self.close_area(how)
            return False
        self.second_begun = True
        self._new_slot()
        return True

    def next_flag(self) -> str | None:
        """The first question of the red-flag list that may still be asked, for code to take when she is held or says
        nothing more in the second part (ruling 73): not cleared by the checks, not among those she may not ask, not
        spoken, and with no wording about thoughts of self-harm. None when none is left, and outside the second part."""
        for question in (self.flags or []) if self.in_second() else []:
            if self.is_cleared(question) or question in self.barred:
                continue
            checks = self.judge(question).checks
            if checks[questions.HOLD] is None and checks[questions.ALREADY_ASKED] is None:
                return question
        return None

    def shown_considered(self) -> list[str]:
        """What her question call is shown as considered: the newest assessment's questions, then those of the red-flag
        list that do not stand there already, letter for letter; in the second part the red-flag list alone. A question
        the checks have once called answered is left out from then on (ruling 41)."""
        shown = [] if self.in_second() else list(self.considered)
        for question in self.flags or []:
            if question not in shown:
                shown.append(question)
        return [question for question in shown if not self.is_cleared(question)]

    # ------------------------------------------- the checks of her list (ruling 41)

    def answers_given(self) -> int:
        return sum(1 for pair in self.pairs if pair.answered_at_s is not None)

    def is_cleared(self, question: str) -> bool:
        return any(found["question"] == question for found in self.cleared)

    def to_check(self, questions: list[str] | None = None) -> list[str]:
        """The listed questions the two checks read before her next question call: those that would be shown, or the
        list given, less any found answered already and any read with these same answers, as their message is the same."""
        given = self.answers_given()
        found = []
        for question in self.shown_considered() if questions is None else questions:
            if question not in found and not self.is_cleared(question) and self.checked_on.get(question) != given:
                found.append(question)
        return found

    def list_checked(self, question: str, first: str | None = None) -> None:
        """What the checks found of a listed question: first, the first check's reasoning, when both called it answered,
        and it is written down once with the place where it was first left out; else it stays, and is read again once a
        new answer has come."""
        if first is None:
            self.checked_on[question] = self.answers_given()
        elif not self.is_cleared(question):
            self.cleared.append({"area": self.current or "", "place": len(self.pairs) + 1, "question": question,
                                 "first": first})

    def next_fixed(self) -> fixed.Question | None:
        """The next of parts 3 to 5, or None when none is left. One she has asked already, by the rule for her own
        questions, is left out and kept with that reason (ruling 32; R28)."""
        while self.fixed_to_ask:
            found = self.fixed_to_ask[0]
            if self.judge(found.question).checks[questions.ALREADY_ASKED] is None:
                return found
            self.fixed_to_ask.pop(0)
            self.left_out.append({"id": found.id, "question": found.question, "reason": questions.ALREADY_ASKED})
        return None

    def _part_begun(self, part: str) -> bool:
        return any(pair.fixed and fixed.part_of(pair.fixed) == part for pair in self.pairs)

    def begin_fixed(self, ending: str) -> None:
        """Parts 1 and 2 are over, by an empty list or by the area call failing twice: the fixed questions follow both
        times (the owner, 19 Dec 2026), and the ending is kept for the doctor."""
        self.fixed_begun, self.ending = True, ending

    def speak_fixed(self, found: fixed.Question, now_s: float) -> Pair:
        """She speaks a fixed question, with the signpost of its part before the first of it that is asked."""
        self.fixed_to_ask.remove(found)
        signpost = None if self._part_begun(found.part) else fixed.signpost(found)
        pair = Pair(len(self.pairs) + 1, found.question, found.area, fixed.FIXED, signpost, now_s, fixed=found.id)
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
            self.ended_after_share = now_s >= self.share_s       # her whole share, the fixed questions in it

    def hand_over(self, doctor: str) -> str:
        return words.hand_over(doctor)

    def for_the_doctor(self) -> dict:
        """What the doctor is shown at the hand-over: nothing is skipped silently (9.8; D41)."""
        return {"ended": self.ended, "ending": words.ENDINGS.get(self.ended or "", ""),
                "after_share": self.ended_after_share, "not_reached": self.not_reached(), "held": list(self.held),
                "fixed_not_reached": [found.question for found in self.fixed_to_ask], "left_out": list(self.left_out),
                "no_answer": [pair.question for pair in self.pairs if pair.answer is None],
                "cleared": [{"place": found["place"], "question": found["question"], "first": found["first"]}
                            for found in self.cleared]}
