"""Whether a question of the assessment is fit for Alba to speak (spec
15.15, ruling 5; R7; 9.2, step 4): decided by code, never by a model, on
the words exactly as the panel shows them. The owner's word of 1 Dec 2026
(the review of the plan of run 11a, point 2): four rules, the first that
fails is the reason.

  (a) one sentence: v1's clean_lay_wording (app/cds.py): no line break, no
      bracket, no full stop, question mark, exclamation mark or semicolon
      before the end, at least 3 words and at most 200 characters;
  (b) a question: it ends with a question mark, which is never added;
  (c) nothing that advises, reassures or interprets: none of the phrases
      below, v1's list of tests/test_speech.py without "you have" and,
      by ruling 21, without "diagnos", which refused a plain question
      about a past diagnosis;
  (d) no diagnosis: no name of a differential of the same pass, compared
      as speech/matching normalises, as a run of whole words.

The phrases are a draft until the owner has seen them with their counts
(the bench alba-fit). They live here as data, so a change is one commit."""

from __future__ import annotations

from dataclasses import dataclass

from openconsult.speech.matching import normalise

ONE_SENTENCE, QUESTION, ADVISES, DIAGNOSIS = "one_sentence", "question", "advises", "diagnosis"
REASONS = (ONE_SENTENCE, QUESTION, ADVISES, DIAGNOSIS)
# v1's LAY_MIN_WORDS and LAY_MAX_CHARS (app/cds.py).
MIN_WORDS = 3
MAX_CHARS = 200
BRACKETS = "()[]{}"
INSIDE = ".?!;"
PHRASES = ("you should", "it's probably", "it is probably", "don't worry", "do not worry", "try not to worry",
           "nothing to worry", "likely", "i think you", "recommend", "you need to take", "it sounds like")
CURLY = {"’": "'", "‘": "'"}


@dataclass(frozen=True)
class Fit:
    ok: bool
    reason: str | None = None
    phrase: str | None = None        # for (c), the phrase found; for (d) nothing of the name is kept


FIT = Fit(True)


def fit_to_speak(question, differentials: list[str] = ()) -> Fit:
    """The verdict on one question, with the names of the same pass's differentials."""
    if not isinstance(question, str):
        return Fit(False, ONE_SENTENCE)
    text = " ".join(question.split())
    if not text or "\n" in question.strip("\n") or any(ch in text for ch in BRACKETS):
        return Fit(False, ONE_SENTENCE)
    body = text[:-1] if text[-1] in ".?!" else text        # the mark at the end is not inside the sentence
    if any(ch in body for ch in INSIDE) or len(text) > MAX_CHARS or len(body.split()) < MIN_WORDS:
        return Fit(False, ONE_SENTENCE)
    if not text.endswith("?"):
        return Fit(False, QUESTION)
    lowered = "".join(CURLY.get(ch, ch) for ch in text.lower())
    for phrase in PHRASES:
        if phrase in lowered:
            return Fit(False, ADVISES, phrase)
    words = normalise(text)
    for name in differentials:
        named = normalise(str(name or ""))
        if named and _holds(words, named):
            return Fit(False, DIAGNOSIS)
    return FIT


def _holds(words: list[str], run: list[str]) -> bool:
    return any(words[i:i + len(run)] == run for i in range(len(words) - len(run) + 1))
