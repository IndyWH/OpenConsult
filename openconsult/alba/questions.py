"""The checks on a question of Alba's own, in code and never by a model (spec
9.2, step 4; 15.16, rulings 1 to 4 and 18 to 20, and the details of run 12b;
R7; R28). In the order of the details, the first that fails is the reason:

  fit             the four rules of the fit check as they stand (15.15, ruling 15), with the names of the newest
                  assessment; in the two areas where naming is the question itself it is given none (ruling 4, the
                  owner's word of 18 Dec 2026 on item 17.1 of the plan of run 12b);
  list            three things or more: a comma with another comma, an and or an or after it in the same stretch
                  (rulings 1 and 20);
  guard_one       a phrase that says what a symptom might mean (ruling 19);
  guard_two       a condition the panel has listed at any pass so far, but in the two areas (ruling 4);
  already_asked   the same words as a question she has spoken, small words left out (R28; 15.15, ruling 41);
  for_the_doctor  a wording about thoughts of self-harm (rulings 3 and 18): not a refusal, a hold for the doctor.

Every check is worked out for the record, so a question that another rule refused first is still known by the
wording it held (the review of the plan, P11). The lists are the owner's files beside this module."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

from openconsult.alba.fit import fit_to_speak
from openconsult.alba.speaking import asked_key
from openconsult.speech.matching import normalise

LISTS = Path(__file__).parent / "lists"
NAMING_AREAS = ("Past illnesses and operations", "Family history")

FIT, LIST, GUARD_ONE, GUARD_TWO, ALREADY_ASKED, HOLD = (
    "fit", "list", "guard_one", "guard_two", "already_asked", "for_the_doctor")
# No check of this file: the reason of a question that two small calls both say the patient has answered (ruling 39).
ALREADY_ANSWERED = "already_answered"
ORDER = (FIT, LIST, GUARD_ONE, GUARD_TWO, ALREADY_ASKED, HOLD)

# The rule of ruling 20, from the second list_c of Cowork's counting script, pattern for pattern: a comma before a
# new clause splits the question into stretches; a comma before an aside is not counted.
QOPEN = r"do you|did you|have you|has|had|are you|are there|is|does|was|were|can you|could you|how|what|when|where|which|who|if"
CLAUSE = re.compile(r",\s*(?:(?:and|or|but)\s+)?(?=(?:" + QOPEN + r")\b)", re.I)
ASIDE = re.compile(r",\s*(?=(?:such as|like|specifically|especially|particularly|including|for example|for instance|even"
                   r"|perhaps|since|because|while|after|before|rather|not|but|either|whether)\b)", re.I)
ANDOR = re.compile(r"\s(?:or|and)\s", re.I)
JOINED = re.compile(r",\s*(or|and)\s", re.I)


def lowered(text: str) -> str:
    """The text as the two lists are held against it: lowered, a curly apostrophe made straight."""
    return text.lower().replace("’", "'")


def _lines(name: str) -> tuple[str, ...]:
    return tuple(line.strip() for line in (LISTS / name).read_text(encoding="utf-8").splitlines() if line.strip())


@lru_cache(maxsize=None)
def self_harm_wordings() -> tuple[str, ...]:
    return _lines("self_harm.txt")


@lru_cache(maxsize=None)
def guard_one_phrases() -> tuple[str, ...]:
    return _lines("guard_one.txt")


@lru_cache(maxsize=None)
def _self_harm() -> re.Pattern:
    # A word is whole when no letter from a to z stands right before or after it (ruling 18, as Cowork counted).
    return re.compile(r"(?<![a-z])(" + "|".join(re.escape(w) for w in self_harm_wordings()) + r")(?![a-z])")


def holds_list(question: str) -> bool:
    """Ruling 20: A, B or C in one stretch. A natural pair has no comma and passes."""
    text = ASIDE.sub(" ", CLAUSE.sub(" ; ", question))
    for stretch in text.split(";"):
        stretch = JOINED.sub(", ", stretch)
        comma = stretch.find(",")
        if comma >= 0 and ("," in stretch[comma + 1:] or ANDOR.search(stretch[comma + 1:])):
            return True
    return False


def guard_one(question: str) -> str | None:
    """Ruling 19: the first phrase found as letters anywhere in the lowered text."""
    text = lowered(question)
    return next((phrase for phrase in guard_one_phrases() if phrase in text), None)


def self_harm(question: str) -> str | None:
    """Ruling 18: the wording found, whole words and phrases on the lowered text."""
    found = _self_harm().search(lowered(question))
    return found.group(1) if found else None


def names_one_of(question: str, names) -> bool:
    """Ruling 4, guard two: a name held as rule four of the fit check holds it, a run of whole words once normalised."""
    words = normalise(question)
    for name in names:
        run = normalise(str(name or ""))
        if run and any(words[i:i + len(run)] == run for i in range(len(words) - len(run) + 1)):
            return True
    return False


@dataclass(frozen=True)
class Verdict:
    ok: bool                   # fit for Alba to speak
    reason: str | None         # the first check that failed, in ORDER; HOLD is a hold, not a refusal
    checks: dict = field(default_factory=dict)   # every check: None when it passed, else what it found

    @property
    def held(self) -> bool:
        return self.reason == HOLD

    @property
    def refused(self) -> bool:
        return not self.ok and not self.held


def check(question, area: str, newest_names=(), listed_names=(), spoken=()) -> Verdict:
    """The verdict on one question of the question call: newest_names are the newest assessment's differentials,
    listed_names every name the panel has listed in this history so far, spoken the questions she has spoken."""
    text = question if isinstance(question, str) else ""
    naming = area in NAMING_AREAS
    fit = fit_to_speak(question, () if naming else list(newest_names))
    asked = {asked_key(said) for said in spoken}
    checks = {
        FIT: None if fit.ok else fit.reason,
        LIST: "list" if text and holds_list(text) else None,
        GUARD_ONE: guard_one(text) if text else None,
        GUARD_TWO: "named" if text and not naming and names_one_of(text, listed_names) else None,
        ALREADY_ASKED: "asked" if text and asked_key(text) in asked else None,
        HOLD: self_harm(text) if text else None,
    }
    reason = next((rule for rule in ORDER if checks[rule] is not None), None)
    if reason == FIT:
        reason = fit.reason      # the fit check's own name for its rule: one_sentence, question, advises, diagnosis
    return Verdict(reason is None, reason, checks)
