"""The interview bench of run 12b (spec 9.9; 15.16, rulings 10, 17, 21 and
22; the details of run 12b): Alba interviews the case-card patient by typed
words, with nobody in the room and no voice. Her history is the app's own
(alba/history.py, questions.py, pairs.py); the alarm, the assessment and
their bookkeeping are the pass's own functions; the played patient is the
job of teaching as it is, given part one of the card alone. Its first
account alone has a prompt of the bench's own beside this file, which
tells every fact the card marks open (ruling 68).

The clock is made by code: a question with its answer takes 36 s, the
owner's figure, or its words at 2.5 a second and 5 s for the turn's waits
when that is longer (drafts); the story, a signpost and the hand-over go
by their words. A turn is her piece, the invitation or
a signpost and question, with the patient's reply. After the story one
pass on it; then the presenting problem opens by code with no area call
and the first question call goes alone (ruling 25; the review of the
plan, P3); the area call is made each time an area closes; after each answer the alarm call and the question
call together, then the assessment (R30; ruling 10). When no area is left
the fixed questions follow, the alarm alone before each and then the
assessment (ruling 32). When the alarm fires
nobody is there to choose: the pause is counted, the made doctor lets her
carry on, the question dropped is made afresh, and an acknowledged alarm
does not pause her again (R29; P2).

One file a call, one file an interview, never written over: a bench that
was stopped is carried on by the same command, which replays the stored
replies in order and sends only what has no file. No word of an interview
goes into the repo."""

from __future__ import annotations

import dataclasses
import hashlib
import json
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from openconsult.alba import history as alba_history, pairs, words
from openconsult.alba.history import History, seconds_of
from openconsult.bench.writer import ResultWriter
from openconsult.consult import cds_pass
from openconsult.consult.messages import Patient
from openconsult.consult.passes import FIRED, NO_ACTION, alarm_key, alarm_state
from openconsult.llm.door import Door, Result
from openconsult.llm.jobs import job as job_named
from openconsult.llm.profile import Sampling
from openconsult.llm.record import ModelCalls
from openconsult.prompts import loader
from openconsult.teaching import bank, frames

KIND = "alba-interviews"
# Drafts of run 12b, each in the gate file's table of thresholds.
TURN_WAIT_S = 5.0                 # the waits of each turn
PAIR_S = 36.0                     # a question with its answer, or its words when longer: the owner's figure (ruling 27)
PATIENT_TEMPERATURE = 0.5         # the played patient alone (15.16, ruling 21)
PATIENT_MAX_TOKENS = 600          # the bench's own limit for the played patient (the review, P7); the job keeps its 300
STORY_PROMPT = Path(__file__).parent / "patient_story.prompt.txt"   # the first account alone (ruling 68); no job of the app knows it
PATIENT_TRIES = 2                 # a failed reply is asked once more, then the pair has no written answer
ALARM_LIMIT_MS = 2000             # the owner's ceiling of ruling 22: the longest she waits for the alarm
DOCTOR = "Dr Example"             # a made name for the hand-over (7.1)
CARDS = (11, 12, 13, 14, 15, 16, 17, 18)
REASONING_FIRST, QUESTION_FIRST = "reasoning_first", "question_first"
INTERVIEWS = "_interviews"        # the writer's folder of one file an interview
NOT_RUN = Result("assessment", False, None, "not_run", "the assessment follows the alarm", 0, 0, None, None)


class EngineGone(Exception):
    """The engine did not answer: the interview stops unstored and the same command carries it on later."""


class CardRefused(Exception):
    pass


@dataclass(frozen=True)
class Plan:
    id: str
    card: int
    minutes: int
    n: int
    seed: int                     # the played patient's seed (ruling 21)
    form: str
    distressed: bool = False
    trial: bool = False


def plans() -> list[Plan]:
    """The 51 of ruling 21: each card at 15 and 60 minutes three times, the third with the question first, and the
    distressed patient of card 17 three times at 15 minutes, the third with the question first."""
    found = []
    for card in CARDS:
        for minutes in (15, 60):
            found += [Plan(f"c{card}-t{minutes}-n{n}", card, minutes, n, card * 1000 + minutes * 10 + n,
                           QUESTION_FIRST if n == 3 else REASONING_FIRST) for n in (1, 2, 3)]
        if card == 17:
            found += [Plan(f"c17d-t15-n{n}", 17, 15, n, 17155 + n, QUESTION_FIRST if n == 3 else REASONING_FIRST, True)
                      for n in (1, 2, 3)]
    return found


# The trial of the review, P6: two interviews outside the 51, one with each form.
TRIALS = (Plan("trial-c13-t15-r", 13, 15, 1, 13999, REASONING_FIRST, trial=True),
          Plan("trial-c13-t15-q", 13, 15, 2, 13998, QUESTION_FIRST, trial=True))


def read_card(number: int, card_file: Path | None = None) -> dict:
    """A card of the bank by its number, or the distressed patient's card from the log folder, held to the bank's own
    check; read, never changed or copied."""
    paths = [Path(card_file)] if card_file else sorted(bank.FOLDER.glob(f"card_{number}_*.json"))
    if len(paths) != 1:
        raise CardRefused(f"no single card {number}")
    data = paths[0].read_bytes()
    card = json.loads(data.decode("utf-8"))
    if not bank.holds(card, bank.read_topics()):
        raise CardRefused(f"{paths[0].name} does not hold to the form of a case")
    return {"card": card, "file": paths[0].name, "sha256": hashlib.sha256(data).hexdigest()}


def stamp(door: Door) -> dict:
    version, digest = door.identity()
    return {"kind": KIND, "engine": door.profile.engine, "engine_version": version, "model_tag": door.profile.tag,
            "model_digest": digest}


def arm_differs(held: dict, door: Door) -> str | None:
    now = stamp(door)
    then = {key: held.get(key) for key in now}
    return None if then == now else f"this folder holds results from {then}; the engine now reports {now}"


def result_of(stored: dict) -> Result:
    return Result(stored["job"], stored["ok"], stored["answer"], stored["failure"], stored["detail"], stored["call_id"],
                  stored["wall_ms"], stored["prompt_tokens"], stored["output_tokens"])


def story_prompt() -> str:
    """The words of the first account, less the file's last line break, as the app's loader reads a prompt."""
    return STORY_PROMPT.read_bytes().decode("utf-8").removesuffix("\n")


def _says_answered(stored: dict) -> bool:
    """Only a check that came back whole and says answered counts; one that failed, was cut or gave no field does not."""
    return bool(stored["ok"]) and (stored["answer"] or {}).get("answered") is True


def listed(flags: dict) -> list[str] | None:
    """The red-flag call's list as its reply gives it; None when the call failed or its reply was cut."""
    return (flags["answer"].get("questions") or []) if flags["ok"] else None


class Interview:
    def __init__(self, door: Door, record: ModelCalls, writer: ResultWriter, plan: Plan, card: dict,
                 doctor: str = DOCTOR, log: Callable = print):
        self.door, self.record, self.writer, self.plan, self.log = door, record, writer, plan, log
        self.card = card
        self.scenario = card["card"]["scenario"]
        who = self.scenario["patient"]
        self.patient = Patient(int(who["age"]), "F" if who["sex"] == "female" else "M")
        self.history = History(plan.minutes)
        self.carried = cds_pass.Carried()
        self.acknowledged: set[str] = set()
        self.conversation: list[tuple[str, str]] = []
        self.doctor = doctor
        self.now = 0.0
        self.step = 0
        self.alarms: list[dict] = []
        self.replies: list[dict] = []
        self.story_facts: list[int] = []  # the facts the first account used, by its own reply
        self.dropped_areas: list[list[str]] = []
        self.area_due = False             # the bound ended an area, or the first part of one, after an answer

    # ----------------------------------------------------------- one call

    def _call(self, kind: str, user: str) -> Callable[[], Result]:
        """The call of one kind, as the app sends it; the played patient alone by the bench's own values."""
        if kind == "patient":
            return self._played(user, loader.prompt(job_named("teaching_patient").prompt))
        if kind == "question" and self.plan.form == QUESTION_FIRST:
            question_job = job_named("alba_question")
            return lambda: self.door.ask_own(question_job, loader.prompt(question_job.prompt),
                                             loader.json_file(f"{question_job.form}.form.question_first"), user)
        job_name = {"question": "alba_question", "area": "alba_area", "flags": "alba_flags", "check": "alba_check",
                    "second_check": "alba_second_check", "list_check": "alba_check",
                    "list_second_check": "alba_second_check"}.get(kind, kind)
        return lambda: self.door.ask(job_name, user)

    def _played(self, user: str, system: str) -> Callable[[], Result]:
        """The played patient's call: its own form, message and values, by the prompt given."""
        patient_job = dataclasses.replace(job_named("teaching_patient"), max_tokens=PATIENT_MAX_TOKENS)
        sampling = Sampling(PATIENT_TEMPERATURE, self.plan.seed)
        return lambda: self.door.ask_own(patient_job, system, loader.form(patient_job.form), user, sampling)

    def _stored(self, kind: str, label: str, user: str, result: Result, **more) -> dict:
        if result.failure == "unreachable":
            raise EngineGone(result.detail)
        row = self.record.get(result.call_id) or {}
        patient = kind == "patient"
        sampling = Sampling(PATIENT_TEMPERATURE, self.plan.seed) if patient else self.door.profile.sampling
        return {**stamp(self.door), "interview": self.plan.id, "label": label, "kind": kind, "job": result.job,
                "form": self.plan.form if kind == "question" else None,
                "sampling": {"temperature": sampling.temperature, "seed": sampling.seed},
                "max_tokens": PATIENT_MAX_TOKENS if patient else job_named(result.job).max_tokens,
                "slot": self.history.slot, "after_answer": sum(1 for p in self.history.pairs if p.answered_at_s is not None),
                "user": user, "request": row.get("request"), "reply": row.get("reply"), "ok": result.ok,
                "failure": result.failure, "detail": result.detail, "answer": result.answer, "call_id": result.call_id,
                "wall_ms": result.wall_ms, "prompt_tokens": result.prompt_tokens, "output_tokens": result.output_tokens,
                "read_ms": row.get("read_ms"), "write_ms": row.get("write_ms"), **more}

    def _name(self, kind: str) -> str:
        self.step += 1
        return f"{self.step:03d}-{kind}"

    def _one(self, kind: str, user: str, call: Callable[[], Result] | None = None) -> dict:
        name = self._name(kind)
        if self.writer.exists(self.plan.id, name):
            return self.writer.read(self.plan.id, name)
        stored = self._stored(kind, name, user, (call or self._call(kind, user))(), together=None)
        self.writer.write(self.plan.id, name, stored)
        return stored

    def _together(self, *calls: tuple[str, str]) -> list[dict]:
        """Calls sent at one moment, each on its thread, the first submitted first (R30): all stored, each with the
        first of the others and with the time from all sent to all answered."""
        names = [self._name(kind) for kind, _ in calls]
        held = [self.writer.read(self.plan.id, name) if self.writer.exists(self.plan.id, name) else None for name in names]
        missing = [i for i, found in enumerate(held) if found is None]
        if not missing:
            return held
        started = time.perf_counter()
        with ThreadPoolExecutor(max_workers=len(calls)) as pool:
            futures = {i: pool.submit(self._call(*calls[i])) for i in missing}
        results = {i: future.result() for i, future in futures.items()}
        both_ms = round(1000 * (time.perf_counter() - started))
        for i in missing:       # a call whose file was kept from a stopped run is never sent again
            kind, user = calls[i]
            held[i] = self._stored(kind, names[i], user, results[i], together=calls[1 if i == 0 else 0][0],
                                   both_ms=both_ms if len(missing) == len(calls) else None)
            self.writer.write(self.plan.id, names[i], held[i])
        return held

    def _send(self, pool: ThreadPoolExecutor, sent: list[dict], kind: str, user: str) -> Callable[[], dict]:
        """One call of a batch, named before it is sent; what it gives back waits for its answer. A call whose file was
        kept from a stopped run is never sent again."""
        name = self._name(kind)
        if self.writer.exists(self.plan.id, name):
            held = self.writer.read(self.plan.id, name)
            sent.append({"kept": True})
            return lambda: held
        future, box = pool.submit(self._call(kind, user)), {}

        def answer() -> dict:
            if not box:
                box["stored"] = self._stored(kind, name, user, future.result())
                sent.append(box["stored"])
            return box["stored"]
        return answer

    def _beside(self, listed_now: list[str], alarm_text: str | None = None,
                words: Callable[[], str] | None = None) -> tuple[dict | None, dict | None]:
        """Ruling 41: the two checks of each listed question, every first check side by side and the second of each one
        it calls answered, beside the alarm when one is due, which is submitted first (R30); then her question call, its
        words made from what they found, while the alarm may still run. All are stored with the whole wait of the slot
        and the seconds of the checks within it."""
        sent: list[dict] = []
        started = time.perf_counter()
        with ThreadPoolExecutor(max_workers=len(listed_now) + 2) as pool:
            alarm = self._send(pool, sent, "alarm", alarm_text) if alarm_text else None
            firsts = {q: self._send(pool, sent, "list_check", pairs.check_message(self.history, self.patient, q))
                      for q in listed_now}
            seconds = {q: self._send(pool, sent, "list_second_check", pairs.check_message(self.history, self.patient, q))
                       for q, first in firsts.items() if _says_answered(first())}
            for q, first in firsts.items():
                both = q in seconds and _says_answered(seconds[q]())
                self.history.list_checked(q, str(first()["answer"].get("reasoning") or "") if both else None)
            list_ms = round(1000 * (time.perf_counter() - started))
            question = self._send(pool, sent, "question", words()) if words else None
            found = (alarm() if alarm else None, question() if question else None)
        whole_ms = round(1000 * (time.perf_counter() - started))
        fresh = not any(stored.get("kept") for stored in sent)
        for stored in sent:
            if stored.get("kept"):
                continue
            stored.update(together="question" if stored["kind"] == "alarm" else "alarm" if alarm_text else None,
                          both_ms=whole_ms if fresh else None, list_ms=list_ms if fresh else None)
            self.writer.write(self.plan.id, stored["label"], stored)
        return found

    def _clear(self, flags: list[str] | None) -> None:
        """The red-flag list read by the two checks as it comes, before the second part is chosen (ruling 41)."""
        listed_now = self.history.to_check(flags or [])
        if listed_now:
            self._beside(listed_now)

    def _area_words(self) -> str:
        """The area call's message at this moment, and the red-flag call's, which is sent the same words (ruling 36)."""
        return pairs.area_message(self.history, self.patient, self.now)

    # ------------------------------------------------------- the patient

    def _patient(self, line: str, first: bool = False) -> str | None:
        """Her words as the doctor's line; the reply, or None when no reply was written after a second asking. The
        first account goes by the bench's own prompt (ruling 68), every later reply by the job's."""
        user = frames.patient_message(self.scenario, list(self.conversation), line)
        call = self._played(user, story_prompt()) if first else None
        self.conversation.append(("doctor", line))
        for _ in range(PATIENT_TRIES):
            stored = self._one("patient", user, call)
            reply = (stored["answer"] or {}).get("reply") if stored["ok"] else None
            self.replies.append({"to": len(self.history.pairs), "ok": stored["ok"], "failure": stored["failure"],
                                 "output_tokens": stored["output_tokens"], "facts_used": (stored["answer"] or {}).get("facts_used")})
            if reply and str(reply).strip():
                self.conversation.append(("patient", str(reply)))
                return str(reply)
        return None

    # ------------------------------------------------------------ the alarm

    def _settle(self, alarm: dict, assessment: dict) -> None:
        passed = cds_pass.settle(result_of(alarm), result_of(assessment), self.carried)
        self.carried = passed.carried
        self.history.assessed(passed.carried.names, passed.assessment.questions if passed.assessment.ok else None)

    def _alarm_pauses(self, alarm: dict) -> bool:
        """P2: FIRED and NO_ACTION both pause her, each key once (R29), counted apart with the place and the state."""
        judged = cds_pass.settle(result_of(alarm), NOT_RUN, self.carried).alarm
        state = alarm_state(judged)
        if state not in (FIRED, NO_ACTION):
            return False
        key = alarm_key(state, judged.actions)
        fresh = key not in self.acknowledged
        self.acknowledged.add(key)        # the made doctor acknowledges, and Alba carries on at once
        self.alarms.append({"call": alarm["label"], "place": len(self.history.pairs), "state": state, "key": key,
                            "paused": fresh, "late": alarm["wall_ms"] > ALARM_LIMIT_MS,
                            "actions": [a.get("action") for a in judged.actions if isinstance(a, dict)]})
        return fresh

    # -------------------------------------------------------- the history

    def run(self) -> dict:
        reply = self._patient(words.INVITATION, first=True)
        self.history.story = reply or ""
        self.story_facts = (self.replies[-1]["facts_used"] or []) if reply else []
        self.now += seconds_of(words.INVITATION) + seconds_of(reply) + TURN_WAIT_S
        alarm_text, assessment_text = cds_pass.messages(pairs.transcript(self.history), self.patient, self.carried)
        alarm, assessment = self._together(("alarm", alarm_text), ("assessment", assessment_text))
        self._alarm_pauses(alarm)
        self._settle(alarm, assessment)
        self.history.begin()               # the presenting problem first, by code, with no area call (ruling 25)
        with_alarm = False                 # after the story the first question call goes alone (P3)
        while self.history.ended is None:
            if self.history.at_wall(self.now):
                self.history.end(alba_history.WALL, self.now)
                break
            with_alarm = self._slot(with_alarm)
        hand_over = self.history.hand_over(self.doctor)
        ended_at = self.now
        self.now += seconds_of(hand_over)
        return self._whole(hand_over, ended_at)

    def _areas(self, stored: dict | None = None) -> bool:
        """The area call, made when an area closes; False when no area is opened (9.7; ruling 25; the drafts of
        the plan, item 3): after an empty list, or one with every area covered, or the call failing twice, the fixed
        questions follow (ruling 32)."""
        while True:
            stored = stored or self._one("area", self._area_words())
            if not stored["ok"]:
                if self.history.area_failed():
                    self.history.begin_fixed(alba_history.AREA_FAILED)
                    return False
                stored = None
                continue
            areas = list(stored["answer"].get("areas") or [])
            self.dropped_areas.append(self.history.choose(areas))
            if self.history.current is None:
                self.history.begin_fixed(alba_history.FINISHED)
                return False
            return True

    def _slot(self, with_alarm: bool) -> bool:
        """One question call, with the alarm after an answer; True when a question was spoken and answered, so the
        next call goes with the alarm."""
        if self.area_due:
            return self._area_after_answer()
        if self.history.fixed_begun:
            return self._fixed(with_alarm)
        kind = self.history.kind_due(self.now)
        listed_now = self.history.to_check()

        def words() -> str:
            return pairs.question_message(self.history, self.patient, kind, self.now)
        if not with_alarm:
            return self._judged(self._beside(listed_now, None, words)[1] if listed_now else self._one("question", words()), kind)
        alarm_text, assessment_text = cds_pass.messages(pairs.transcript(self.history), self.patient, self.carried)
        alarm, question = self._beside(listed_now, alarm_text, words)
        paused = self._alarm_pauses(alarm)
        self._settle(alarm, self._one("assessment", assessment_text))
        if paused and alarm["wall_ms"] <= ALARM_LIMIT_MS:
            asked = (question["answer"] or {}).get("question") if question["ok"] else None
            self.history.attempt(asked, "dropped", kind, self.history.judge(asked) if asked else None)
            return False                   # the question dropped is made afresh, alone
        return self._judged(question, kind)

    def _judged(self, stored: dict, kind: str) -> bool:
        if not stored["ok"]:
            self.history.attempt(None, "failed", kind)
            return self._failed_try()
        answer = stored["answer"]
        if answer.get("nothing_more"):
            self.history.attempt(answer.get("question") or None, "nothing_more", kind)
            if self._from_her_list("nothing_more", kind):
                return True
            self._ends(alba_history.NOTHING_MORE)
            return False
        question = answer.get("question")
        verdict = self.history.judge(question)
        if verdict.held:
            self.history.attempt(question, "held", kind, verdict)
            if self._from_her_list("held", kind):
                return True
            if self.history.slot_held_out():
                self._ends(alba_history.THREE_HOLDS)
            return False
        if not verdict.ok:
            self.history.attempt(question, "refused", kind, verdict)
            return self._failed_try()
        if self._answered_already(question, kind, verdict):
            return self._failed_try()
        return self._spoken(question, kind, verdict)

    def _from_her_list(self, after: str, kind: str) -> bool:
        """Ruling 73: in the second part, after a reply held for the doctor or one that says nothing more, code takes the
        next question of her red-flag list that may be asked, letter for letter, through every check of a question of
        hers; one refused or stopped is no failed try, and the next is taken. True when one was spoken."""
        while (question := self.history.next_flag()) is not None:
            verdict = self.history.judge(question)
            if not verdict.ok:
                self.history.attempt(question, "refused", kind, verdict, after)
            elif not self._answered_already(question, kind, verdict, after):
                return self._spoken(question, kind, verdict, after)
        return False

    def _spoken(self, question: str, kind: str, verdict, taken_after: str | None = None) -> bool:
        self._answer_to(self.history.speak(question, kind, self.now, verdict, taken_after))
        if self.history.bound_reached():              # ended by code, with no question call (ruling 24)
            if not self.history.in_first():
                self.history.close_area(alba_history.BOUND)
            self.area_due = True
        return True

    def _answered_already(self, question: str, kind: str, verdict, taken_after: str | None = None) -> bool:
        """Ruling 39: before she speaks a question a call wrote, two small calls on one message; the second is sent only
        when the first says answered, and only both together stop it. One that fails or is cut stops nothing (R30)."""
        user, reasonings = pairs.check_message(self.history, self.patient, question), []
        for check in ("check", "second_check"):
            stored = self._one(check, user)
            if not stored["ok"] or stored["answer"].get("answered") is not True:
                return False
            reasonings.append(str(stored["answer"].get("reasoning") or ""))
        self.history.stopped(question, kind, verdict, *reasonings, taken_after)
        return True

    def _ends(self, how: str) -> None:
        """An area ends with no answer waiting for its alarm. The first part of the presenting problem ends with the
        red-flag call, sent alone, and the second part follows when it lists any (ruling 37); else the area closes and
        the area call is made."""
        if self.history.in_first():
            flags = listed(self._one("flags", self._area_words()))
            self._clear(flags)
            if self.history.first_part_ended(how, flags):
                return
        else:
            self.history.close_area(how)
        self._areas()

    def _answer_to(self, pair: alba_history.Pair) -> None:
        line = f"{pair.signpost} {pair.question}" if pair.signpost else pair.question
        reply = self._patient(line)
        self.now += seconds_of(pair.signpost) + max(PAIR_S, seconds_of(pair.question) + seconds_of(reply) + TURN_WAIT_S)
        self.history.answered(reply, self.now)

    def _fixed(self, with_alarm: bool) -> bool:
        """One fixed question (ruling 32), which no call writes: after an answer the alarm alone, which she waits for
        and which may pause her, then the assessment. With none left her history ends."""
        if with_alarm:
            alarm_text, assessment_text = cds_pass.messages(pairs.transcript(self.history), self.patient, self.carried)
            alarm = self._one("alarm", alarm_text)
            self._alarm_pauses(alarm)
            self._settle(alarm, self._one("assessment", assessment_text))
        found = self.history.next_fixed()
        if found is None:
            self.history.end(self.history.ending, self.now)
            return False
        self._answer_to(self.history.speak_fixed(found, self.now))
        return True

    def _area_after_answer(self) -> bool:
        """The bound ended an area after an answer: the alarm for that answer goes together with the area call (R30), or
        with the red-flag call at the end of the first part of the presenting problem (ruling 37), then the assessment;
        a pause here drops nothing, as no question waits. Her next question goes alone."""
        self.area_due, first = False, self.history.in_first()
        alarm_text, assessment_text = cds_pass.messages(pairs.transcript(self.history), self.patient, self.carried)
        alarm, found = self._together(("alarm", alarm_text), ("flags" if first else "area", self._area_words()))
        if first:
            self._clear(listed(found))
        self._alarm_pauses(alarm)
        self._settle(alarm, self._one("assessment", assessment_text))
        if not (first and self.history.first_part_ended(alba_history.BOUND, listed(found))):
            self._areas(None if first else found)
        return False

    def _failed_try(self) -> bool:
        """Two failed tries in a slot close the area, not her history, and the area call is made (ruling 23)."""
        if self.history.slot_failed_out():
            self._ends(alba_history.TWO_FAILED)
        return False

    def _whole(self, hand_over: str, ended_at: float) -> dict:
        found = self.history
        return {**stamp(self.door), "plan": dataclasses.asdict(self.plan), "card_file": self.card["file"],
                "card_sha256": self.card["sha256"], "patient": dataclasses.asdict(self.patient), "doctor": self.doctor,
                "intended_s": found.intended_s, "share_s": found.share_s, "invitation": words.INVITATION,
                "story": found.story, "story_facts": self.story_facts,
                "story_prompt_sha256": hashlib.sha256(STORY_PROMPT.read_bytes()).hexdigest(),
                "chosen": found.chosen, "dropped_areas": self.dropped_areas,
                "covered": [{"area": area, "opened": opened, "closed": found.closed_how.get(area)}
                            for area, opened in found.covered], "allowance": found.allowance,
                "to_come": found.to_come, "pairs": [dataclasses.asdict(pair) for pair in found.pairs],
                "attempts": [dataclasses.asdict(attempt) for attempt in found.attempts], "barred": found.barred,
                "listed": found.listed, "stops": found.stops, "cleared": found.cleared, "flags": {"asked": found.flags_asked, "questions": found.flags},
                "second_part": {"begun": found.second_begun, "first_ended": found.first_ended,
                                "allowance": found.second_allowance},
                "second_cleared": found.second_cleared,
                "alarms": self.alarms, "replies": self.replies,
                "for_the_doctor": found.for_the_doctor(), "ended_at_s": ended_at, "hand_over": hand_over,
                "history_s": self.now, "calls": self.step}
