"""Alba's part of one live consultation (spec 15.15, rulings 4, 5, 9 and
12; R6, R7, R14, R15, R16, R28; V1_LESSONS 4.15, 4.17 and 4.19): the tap,
the sentence that tells the patient, Stop Alba, and the span of silence.

The page sends which question was tapped, by its pass and its place,
never its words; the words are taken from the server's own record of the
panel that showed them, and spoken only if code finds them fit. The first
tap of a consultation says the owner's sentence first, in the same span,
and the patient counts as told only when that sentence was played past
its end. One thing at a time: from the hand-over to the end of the tail
no tap acts. Every refusal is said on the page and written to the audit
log with its reason and no word of the question."""

from __future__ import annotations

import threading
from dataclasses import dataclass

from openconsult.alba import pages, words
from openconsult.alba.fit import fit_to_speak
from openconsult.alba.said import (CONSULTATION_STOPPED, ENDED, FAILED, PAGE_GONE, QUESTION, STOPPED, TELLING, BY_ITSELF,
                                   Part, Said)
from openconsult.alba.silence import tail_of
from openconsult.alba.voice import silence
from openconsult.speech.matching import normalise

# The pause between the sentence that tells the patient and the question (a draft of run 11a).
PAUSE_S = 0.4
PAGE_EVENTS = {"ended": ENDED, "stopped": STOPPED, "failed": FAILED}


@dataclass
class Open:
    """The span in hand: whose page plays it, what it says, and where."""
    n: int
    owner: object
    pass_n: int
    place: int
    sound_s: float
    telling_s: float | None        # where the sentence that tells the patient ends in the sound, when it is there
    key: str = ""                  # the question's words, to find it again in a later pass
    speaking: bool = True          # False once the page has said the end: the tail is running
    stop_asked: bool = False       # Stop Alba pressed on another page of the same consultation


@dataclass(frozen=True)
class Handed:
    header: dict
    pcm: bytes


@dataclass(frozen=True)
class Refused:
    reason: str                    # for the audit line
    sentence: str                  # for the page


def key_of(text: str) -> str:
    return " ".join(normalise(text))


# Rule A2 of gate 2, the owner's ruling of 19:48 UTC on 7 Dec 2026 (run 11b): two questions are the same question asked
# again when, leaving out these words, they hold exactly the same words in any order. The 63 small words of the gate, and
# seven more. None is a word of negation, side, time, number or a part of the body.
SAME_LEAVES_OUT = frozenset("""a an the you your yours i me my we our us it its this that these those there is are was
were be been being am do does did have has had any anything anyone anybody of to in on at for with about from by into
and or as so can could would will should may might feel felt get got
experience experienced experiencing notice noticed noticing known""".split())


def asked_key(text: str) -> str:
    """The key of the asked set alone (rule A2): its other words, each once, in order of the alphabet. A question of
    small words alone keeps its own exact key, so it is the same only as itself."""
    left = sorted({w for w in normalise(text) if w not in SAME_LEAVES_OUT})
    return "A2 " + " ".join(left) if left else "exact " + key_of(text)


class Speaking:
    def __init__(self, consultation, voice, said: Said, voice_on: bool, check: dict | None, check_for=None):
        self.c = consultation
        self.voice = voice
        self.said = said
        self.voice_on = bool(voice_on)
        self.check = check                     # the newest check at Start: it decides until the page names its devices
        self._check_for = check_for            # (speaker, microphone) -> the newest check for them, as at Start
        self.devices: tuple[str, str] | None = None
        self.open: Open | None = None
        self.making = False
        rows = said.of(consultation.id)
        self.rows = rows                       # her rows as they stand, for the transcript panel
        self.span_n = max((r["span"] for r in rows), default=0)
        self.told = any(r["told"] == 1 for r in rows)
        self.asked = {asked_key(r["words"]) for r in rows if r["kind"] == QUESTION and r["how"] == ENDED}
        self._ask_lock = threading.Lock()

    # ------------------------------------------------------------ state

    def check_in_force(self) -> dict | None:
        """The check that decides (ruling 23): the newest for the speaker and the microphone in use where the page
        has named them, else the newest of all at Start."""
        if self.devices is not None and self._check_for is not None:
            return self._check_for(*self.devices)
        return self.check

    def off_reason(self) -> str | None:
        """Why no tap acts now, the first that holds, or None (R15)."""
        if not self.voice.installed:
            return words.TAP_NOT_INSTALLED
        if not self.voice_on:
            return words.TAP_OFF_AT_START
        if self.voice.state == "failed":
            return words.VOICE_STOPPED.format(reason=self.voice.reason)
        check = self.check_in_force()
        if check is None:
            return words.TAP_DEVICE_CHANGED if self.check is not None and self.devices is not None else words.TAP_NO_CHECK
        if check.get("passed") == 0:                    # every row the check writes says passed, 1 or 0
            return words.TAP_CHECK_FAILED
        if self.c.capture is None or self.devices is None:
            return words.TAP_NO_MICROPHONE
        if self.devices != (check["speaker"], check["microphone"]):
            return words.TAP_DEVICE_CHANGED
        if self.open is not None or self.making:
            return words.TAP_SPEAKING
        return None

    def state(self) -> dict:
        panel = self.c.passes.panel
        names = [d.get("condition") for d in panel.differentials if isinstance(d, dict)]
        questions = [{"fit": fit_to_speak(q, names).ok, "asked": asked_key(q) in self.asked if isinstance(q, str) else False}
                     for q in panel.questions]
        speaking = None
        if self.open is not None:
            # Where her question stands in the panel shown now: a pass may land while she speaks, and Stop Alba
            # must stand all the same (R15). None when the new pass no longer holds it: the page then shows Stop alone.
            now = [k for k, q in enumerate(panel.questions) if isinstance(q, str) and key_of(q) == self.open.key]
            speaking = {"span": self.open.n, "pass": self.open.pass_n, "place": self.open.place, "place_now": now[0] if now else None,
                        "speaking": self.open.speaking, "stop_asked": self.open.stop_asked}
        return {"off": self.off_reason(), "speaking": speaking, "pass": panel.n, "questions": questions, "told": self.told,
                "said": pages.entries_of(self.rows)}

    def devices_from(self, speaker, microphone) -> None:
        with self.c.lock:
            found = (str(speaker or ""), str(microphone or ""))
            if found != self.devices:
                self.devices = found
                self.c._changed()

    # -------------------------------------------------------------- tap

    def ask(self, owner, message: dict) -> Handed | Refused:
        """One tap: checked, made, then handed over with the span begun."""
        if not self._ask_lock.acquire(blocking=False):
            return self._refuse("speaking", words.TAP_SPEAKING)
        try:
            return self._ask(owner, message)
        finally:
            self._ask_lock.release()

    def _ask(self, owner, message: dict) -> Handed | Refused:
        with self.c.lock:
            found = self._question(message)
            if isinstance(found, Refused):
                return found
            pass_n, place, question = found
            tell = not self.told
            self.making = True
            self.c._changed()
        try:
            made = self._make(pass_n, place, question, tell)
        except Exception:
            made = None
        with self.c.lock:
            self.making = False
            self.c._changed()
            if isinstance(made, Refused) or made is None:
                return made or self._refuse("worker_failed", words.VOICE_STOPPED.format(reason="no sound"))
            if self.c.state != "live":
                return self._refuse("consultation_stopped", words.TAP_STOPPED)
            pcm, rate, parts, telling_s = made
            self.span_n += 1
            sound_s = len(pcm) / 2 / rate
            tail_s = tail_of(self.check_in_force().get("tail_s"))
            began = self.c.begin_span(self.span_n, sound_s, tail_s)
            self.said.add_span(self.c.id, self.span_n, parts, began, tail_s, self.voice.stamp)
            self.rows = self.said.of(self.c.id)
            self.open = Open(self.span_n, owner, pass_n, place, sound_s, telling_s, key=key_of(question))
            self.c.audit.record("alba.spoke", f"consultation {self.c.id}: span {self.span_n}, "
                                              f"{'the telling and ' if tell else ''}pass {pass_n} place {place}")
            self.c._changed()
            return Handed({"type": "alba", "span": self.span_n, "rate": rate, "sound_s": round(sound_s, 3),
                           "telling_s": telling_s}, pcm)

    def _question(self, message: dict):
        """The pass and place the page named, and the words the server holds there; or the refusal."""
        if self.c.state != "live":
            return self._refuse("consultation_stopped", words.TAP_STOPPED)
        if any(k in message for k in ("words", "text", "question")):
            return self._refuse("words_sent", words.TAP_GONE)
        reason = self.off_reason()
        if reason is not None:
            return self._refuse("off", reason)
        try:
            pass_n, place = int(message.get("pass")), int(message.get("place"))
        except (TypeError, ValueError):
            return self._refuse("no_such_question", words.TAP_GONE)
        shown = self.c.passes.shown.get(pass_n)
        if shown is None or not 0 <= place < len(shown[0]):
            return self._refuse("no_such_question", words.TAP_GONE)
        questions, names = shown
        question = questions[place]
        verdict = fit_to_speak(question, names)
        if not verdict.ok:
            return self._refuse(f"not_fit {verdict.reason}", words.TAP_NOT_FIT)
        if asked_key(question) in self.asked:
            return self._refuse("asked_already", words.TAP_ASKED)
        return pass_n, place, question

    def _make(self, pass_n: int, place: int, question: str, tell: bool):
        """The span's sound: the sentence that tells, a pause, the question; or the question alone."""
        problem = self.voice.ready()
        if problem is not None:
            return self._refuse("worker_failed", problem)
        parts, pieces, at, rate = [], [], 0.0, None
        texts = ([(TELLING, words.TELLING)] if tell else []) + [(QUESTION, question)]
        telling_s = None
        for kind, text in texts:
            sound = self.voice.speak(text)
            if not sound.ok:
                return self._refuse("worker_failed", sound.error)
            rate = rate or sound.rate
            if kind == TELLING:
                telling_s = round(sound.seconds, 3)
            parts.append(Part(kind, text, None if kind == TELLING else pass_n, None if kind == TELLING else place, at, sound.seconds))
            pieces.append(sound.pcm)
            at += sound.seconds
            if kind == TELLING:
                pieces.append(silence(PAUSE_S, rate))
                at += PAUSE_S
        return b"".join(pieces), rate, parts, telling_s

    def _refuse(self, reason: str, sentence: str) -> Refused:
        self.c.audit.record("alba.refused", f"consultation {self.c.id}: {reason}")
        return Refused(reason, sentence)

    # ------------------------------------------------------- the page

    def page_said(self, owner, message: dict) -> None:
        """played, ended, stopped or failed, from the page that plays the span."""
        event = str(message.get("event") or "")
        with self.c.lock:
            span = self.open
            if span is None or span.owner is not owner or message.get("span") != span.n:
                return                                  # late, or from another page
            if event == "played":
                self.said.played(self.c.id, span.n, self.c.silence.seconds(self.c.silence.received))
                return
            if event not in PAGE_EVENTS or not span.speaking:
                return
            at_s = _seconds(message.get("at_s"))
            held = _whole(message.get("held"))
            reason = str(message.get("reason") or "")[:200] or None
            self._end(PAGE_EVENTS[event], None if event == "ended" else at_s, held, reason if event == "failed" else None)

    def _end(self, how: str, at_s: float | None, held: int = 0, failure: str | None = None) -> None:
        span = self.open
        span.speaking = False
        now = self.c.silence.seconds(self.c.silence.received)
        self.said.end_span(self.c.id, span.n, how, now, at_s, failure)
        if span.telling_s is not None and (how == ENDED or (at_s is not None and at_s >= span.telling_s)):
            self.told = True
        self.rows = self.said.of(self.c.id)
        for row in self.rows:
            if row["span"] == span.n and row["kind"] == QUESTION and row["how"] == ENDED:
                self.asked.add(asked_key(row["words"]))
        self.c.audit.record("alba.ended", f"consultation {self.c.id}: span {span.n}, {how}")
        self.c.end_speaking(held)
        self.c._changed()

    def page_gone(self, owner) -> None:
        with self.c.lock:
            if self.open is not None and self.open.owner is owner and self.open.speaking:
                self._end(PAGE_GONE, None)

    def stop_pressed(self, owner) -> None:
        """Stop Alba on a page that does not play the span: the page that
        plays it is told by its state, stops her and says where."""
        with self.c.lock:
            if self.open is not None and self.open.speaking and self.open.owner is not owner:
                self.open.stop_asked = True
                self.c._changed()

    def consultation_stopped(self) -> None:
        with self.c.lock:
            if self.open is not None and self.open.speaking:
                self._end(CONSULTATION_STOPPED, None)

    def closed(self, closed) -> None:
        """The span's silence has ended (called by the consultation, its lock held)."""
        if self.open is None or self.open.n != closed.n:
            return
        if closed.by_itself and self.open.speaking:
            self.open.speaking = False
            self.said.end_span(self.c.id, closed.n, BY_ITSELF, self.c.silence.seconds(closed.silence_to), None)
            self.c.audit.record("alba.ended", f"consultation {self.c.id}: span {closed.n}, {BY_ITSELF}")
        self.said.silence_ended(self.c.id, closed.n, self.c.silence.seconds(closed.silence_to))
        self.rows = self.said.of(self.c.id)
        self.open = None
        self.c._changed()


def _seconds(value) -> float | None:
    try:
        found = float(value)
    except (TypeError, ValueError):
        return None
    return found if found >= 0 else None


def _whole(value) -> int:
    try:
        return max(0, int(value))
    except (TypeError, ValueError):
        return 0
