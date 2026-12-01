"""The live page and its socket (spec 15.10, The live page, The
recording; R15, R18; 11.5 rule 3). The page is rendered by the
consultation's state; the socket carries the sound in and the page's
state out. Nothing waits on a model call here: the sound goes to the
consultation on a thread, and the state is sent whenever it has changed.
Stop is a form post, so it acts with or without the socket."""

from __future__ import annotations

import asyncio
import json

from fastapi import APIRouter, Depends, Request, WebSocket, WebSocketDisconnect

from openconsult import words
from openconsult.alba import words as alba_words
from openconsult.alba.speaking import Handed
from openconsult.consult import earlier, speakers, stop as stop_module
from openconsult.consult.live import ANSWERED, FINAL, LIVE, Capture
from openconsult.settings.path import path_of
from openconsult.settings.statement import mark_lines, statement_for
from openconsult.web import guards, review
from openconsult.web.guards import Redirect, parts
from openconsult.web.pages import form_fields, refuse, render

router = APIRouter()
PIECE_S = 0.25           # the size the page sends, as the self-test and the bench send it

# The sentences the page script renders, handed to it as data so that no
# sentence lives in a script (15.6: every sentence in one file).
SCRIPT_WORDS = ("LISTENING", "WAITING_FOR_WORDS", "PASS_RUNNING", "FROM_EARLIER_PASS", "PASS_FAILED", "ALARM_NONE",
                "ALARM_FIRED", "ALARM_NO_ACTION", "ALARM_NOT_JUDGED", "ALARM_ARRANGED", "SHOW_REASONING",
                "EARLIER_ALARMS", "ACKNOWLEDGE", "ACKNOWLEDGED", "CLOCK_USED", "CLOCK_OVER", "SPEECH_STOPPED",
                # A lost connection (15.13, ruling 29).
                "ALARM_NOT_LISTENING", "TRYING_AGAIN", "CONNECTION_BACK",
                "SPEECH_STARTING", "MIC_REFUSED", "RATE_NOT_GIVEN", "SOCKET_LOST", "SOCKET_BACK", "QUESTIONS", "SIGNS",
                "DIFFERENTIALS",
                "SPEAKER_WORD", "ALARM_NAMED", "CLOSE", "EARLIER_NOTES_IN_USE",
                # The guideline panel (8b).
                "GUIDELINE_NO_CORPUS", "GUIDELINE_NOT_INSTALLED", "GUIDELINE_WORKER_FAILED", "GUIDELINE_WAITING",
                "GUIDELINE_SEARCHING", "GUIDELINE_FOR", "GUIDELINE_NOT_COVERED", "GUIDELINE_MODEL_SAID", "GUIDELINE_FAILED",
                "GUIDELINE_INDEX_MODEL", "GUIDELINE_FROM_EARLIER", "GUIDELINE_PROVENANCE", "GUIDELINE_CITED",
                "GUIDELINE_SOURCE_LINE", "GUIDELINE_PASSAGE_TITLE")
# Alba's (run 11a), from her own file of sentences, handed to the scripts in a block of their own.
ALBA_SCRIPT_WORDS = ("ASK_WITH_ALBA", "STOP_ALBA", "ALBA_ASKED", "ALBA_SAID", "ASKED", "STOPPED_BY_YOU", "PLAY_FAILED",
                     "TAP_SPEAKING", "NOT_TOLD")


def script_words() -> dict:
    return {name: getattr(words, name) for name in SCRIPT_WORDS}


def alba_script_words() -> dict:
    return {name: getattr(alba_words, name) for name in ALBA_SCRIPT_WORDS}


def running(request: Request, consultation_id: int):
    consultation = parts(request).running.get(consultation_id)
    if consultation is None:
        raise Redirect("/")
    return consultation


def model_line(request: Request, consultation) -> str:
    # From the consultation's own row, as the review page reads it: the path it started with (7.3; R20).
    return review.model_line_of(parts(request).consultations.get(consultation.id))


@router.get("/consultations/{consultation_id}")
async def consultation_page(request: Request, consultation_id: int, user=Depends(guards.logged_in)):
    """The page by the consultation's state: live, stopping, or final,
    when the review page is built from the tables (6b), the same for a
    consultation of this run and one opened after a restart."""
    consultation = parts(request).running.get(consultation_id)
    if consultation is not None and consultation.state == LIVE:
        return live_page(request, user, consultation)
    if consultation is not None and consultation.state != FINAL:
        stop_module.continue_resumed(consultation)     # a consultation found stopping at a restart goes on when opened
        return stopping_page(request, user, consultation)
    return review.review_page(request, user, consultation_id)


def earlier_panel(p, consultation) -> list[dict] | None:
    """The earlier-notes panel (ruling 4): the last three notes approved
    before this consultation started, each with its line and its four
    sections; None when the switch is off for this consultation, or no
    switch was offered."""
    row = p.consultations.get(consultation.id)
    if not row or not row["earlier_notes_shown"]:
        return None
    notes = earlier.panel_notes(p.notes, consultation.patient.id, consultation.started_at, consultation.id)
    return [{"id": note.consultation_id, "date": words.plain_date(note.started_at), "headline": note.headline(),
             "sections": [(words.SECTION_WORDS[s], note.sections[s]) for s in words.SECTION_WORDS]} for note in notes]


def live_page(request: Request, user, consultation, refused=None):
    state = consultation.page_state()
    p = parts(request)
    return render(request, "live.html", user=user, active="new_patient", consultation=consultation, state=state,
                  state_json=json.dumps(state), words_json=json.dumps(script_words()),
                  alba_words_json=json.dumps(alba_script_words()),
                  model_line=model_line(request, consultation), patient=consultation.patient, piece_s=PIECE_S,
                  earlier=earlier_panel(p, consultation),
                  # The cloud mark, for the whole consultation, by the path it started with (15.13, ruling 5).
                  mark=mark_lines(path_of(p.consultations.get(consultation.id))))


def stopping_page(request: Request, user, consultation, refused=None):
    """While Stop runs: the named stage, with a quiet refresh each second
    (a spinner only for a named in-progress state, V1_LESSONS 5.3); at the
    who-spoke stage the question, which waits (ruling 7), until the answer
    is taken."""
    state = consultation.page_state()
    # The question only until the answer is taken; then the page says so and moves on by itself (15.12 ruling 28; R15).
    asking = state["stop_stage"] == "who_spoke" and not state["answered"]
    stage = ANSWERED if state["stop_stage"] == "who_spoke" and state["answered"] else state["stop_stage"]
    # The question after a lost connection (15.13, ruling 29): it waits, as the question which speaker was you does.
    pressing = state["stop_stage"] == "lost" and consultation.send_after_loss is None
    started = consultation.stage_started
    seconds = max(0, round((consultation.clock() - started).total_seconds())) if started is not None else 0
    rows = consultation.rows.transcript_lines(consultation.id) if asking else []
    # One question for each speech session that has a speaker (ruling 29): one part where the connection held.
    asked = speakers.parts_to_ask(rows)
    context = dict(user=user, active="new_patient", consultation=consultation, state=state, asking=asking,
                   stage_line=words.STAGE_LINES.get(stage or "", "").format(seconds=seconds), patient=consultation.patient,
                   page_path=f"/consultations/{consultation.id}", refresh_every=0 if asking or pressing else 1,
                   pressing=pressing,
                   options=speakers.options(rows) if asking else [], parts_asked=asked if len(asked) > 1 else [],
                   # The stretch a lost connection left with no transcript, named by its times.
                   lost=[words.WARN_NO_TRANSCRIPT.format(start=start, end=end)
                         for start, end in stop_module.lost_stretches(consultation)] if asking else [])
    if pressing:
        context.update(lost_question(request, consultation))
    if refused:
        return refuse(request, "stopping.html", refused[0], refused[1], **context)
    return render(request, "stopping.html", **context)


def lost_question(request: Request, consultation) -> dict:
    """What the question after a lost connection shows: the stretch by its
    times, and the statement of the consultation's own path with the lines
    of ruling 33 in their places, whose checksum goes with the press."""
    row = parts(request).consultations.get(consultation.id)
    return {"lost": [words.LOST_QUESTION.format(start=start, end=end) for start, end in stop_module.lost_stretches(consultation)],
            "at_the_press": statement_for(path_of(row), at_the_press=True)}


@router.post("/consultations/{consultation_id}/whole")
async def whole(request: Request, consultation_id: int, user=Depends(guards.logged_in)):
    """The one press after a lost connection (15.13, ruling 29): send the
    recording once for the whole transcript, or go on without. Never by
    itself; a press that is not one of the two is refused on the control."""
    consultation = running(request, consultation_id)
    fields = await form_fields(request)
    if consultation.stop_stage != "lost" or consultation.send_after_loss is not None:
        raise Redirect(f"/consultations/{consultation.id}")     # pressed already: the page has moved on
    if fields.get("send") not in ("yes", "no"):
        return stopping_page(request, user, consultation, refused=("send-whole", words.PICK_ONE))
    stop_module.press(consultation, fields["send"] == "yes", fields.get("sha256"))
    raise Redirect(f"/consultations/{consultation.id}")


@router.post("/consultations/{consultation_id}/speakers")
async def answer(request: Request, consultation_id: int, user=Depends(guards.logged_in)):
    """Which speaker was you (ruling 7): the answer sets the labels and the
    finaliser goes on. A second answer, or none picked, is refused on the
    control (R15)."""
    consultation = running(request, consultation_id)
    fields = await form_fields(request)
    picked = fields.get("speaker", "")
    if consultation.stop_stage != "who_spoke" or consultation.doctor_speaker is not None:
        raise Redirect(f"/consultations/{consultation.id}")     # answered already: the page has moved on
    asked = speakers.sessions_to_ask(consultation.rows.transcript_lines(consultation.id))
    if len(asked) > 1:
        # One answer for each part, taken together: a part left unanswered is refused on the control (R15).
        answers = {session: fields.get(f"speaker_{session}", "") for session in asked}
        if not all(answers.values()) or not stop_module.answer_parts(consultation, answers):
            return stopping_page(request, user, consultation, refused=("answer", words.PICK_ONE_EACH))
    elif not picked or not stop_module.answer(consultation, picked):
        return stopping_page(request, user, consultation, refused=("answer", words.PICK_ONE))
    raise Redirect(f"/consultations/{consultation.id}")


@router.post("/consultations/{consultation_id}/stop")
async def stop(request: Request, consultation_id: int, user=Depends(guards.logged_in)):
    """Stop: the first press stops the consultation; a second press while
    one is finalising waits for it and is answered with the page as it
    stands (V1_LESSONS 1.12; R15: never swallowed)."""
    consultation = running(request, consultation_id)
    consultation.stop()
    raise Redirect(f"/consultations/{consultation.id}")


# ------------------------------------------------------------- the socket

def capture_from(message: dict) -> Capture | None:
    """The page's first message: the three values as the browser applied
    them (true, false or null when it could not say) and the rate."""
    try:
        rate = int(message["rate"])
    except (KeyError, TypeError, ValueError):
        return None
    if rate <= 0:
        return None
    return Capture(_three(message.get("echo_cancellation")), _three(message.get("noise_suppression")),
                   _three(message.get("auto_gain")), rate)


def _three(value) -> bool | None:
    return None if value is None else bool(value)


@router.websocket("/consultations/{consultation_id}/sound")
async def sound(websocket: WebSocket, consultation_id: int):
    if not guards.socket_allowed(websocket) or guards.socket_user(websocket) is None:
        await websocket.close(code=1008)
        return
    consultation = websocket.app.state.parts.running.get(consultation_id)
    if consultation is None:
        await websocket.close(code=1008)
        return
    await websocket.accept()
    sent = -1
    page = object()            # this page, which alone plays the span it asked for (15.15, ruling 4)
    try:
        sent = await _send_state(websocket, consultation, sent)
        while True:
            message = await websocket.receive()
            if message["type"] == "websocket.disconnect":
                break
            await _handle(consultation, message, websocket, page)
            sent = await _send_state(websocket, consultation, sent)
    except WebSocketDisconnect:
        pass
    finally:
        # The page has gone: its script stopped her sound as it closed, so her span ends here (ruling 4).
        if consultation.alba is not None:
            consultation.alba.page_gone(page)


async def _handle(consultation, message: dict, websocket: WebSocket | None = None, page=None) -> None:
    if message.get("bytes"):
        await asyncio.to_thread(consultation.sound, message["bytes"])
        return
    try:
        data = json.loads(message.get("text") or "")
    except ValueError:
        return
    if not isinstance(data, dict):
        return
    if data.get("type") == "capture":
        capture = capture_from(data)
        if capture is not None:
            await asyncio.to_thread(consultation.begin_sound, capture)
    elif data.get("type") == "acknowledge":
        consultation.acknowledge(str(data.get("key", "")))
    elif consultation.alba is not None and data.get("type") in ALBA_MESSAGES:
        await _alba(consultation.alba, data, websocket, page)


ALBA_MESSAGES = ("ask", "alba", "stop_alba", "devices")


async def _alba(alba, data: dict, websocket: WebSocket | None, page) -> None:
    """A tap (by its pass and place), the page's word on the span it plays,
    Stop Alba from another page, or the speaker and microphone in use."""
    kind = data["type"]
    if kind == "ask":
        done = await asyncio.to_thread(alba.ask, page, data)
        if websocket is None:
            return
        if isinstance(done, Handed):
            # The span has begun: the header, then her sound, on the line that carries the microphone's sound.
            await websocket.send_text(json.dumps(done.header))
            await websocket.send_bytes(done.pcm)
        else:
            await websocket.send_text(json.dumps({"type": "alba_refused", "sentence": done.sentence}))
    elif kind == "alba":
        alba.page_said(page, data)
    elif kind == "stop_alba":
        alba.stop_pressed(page)
    else:
        alba.devices_from(data.get("speaker"), data.get("microphone"))


async def _send_state(websocket: WebSocket, consultation, sent: int) -> int:
    if consultation.version == sent and consultation.state == LIVE:
        return sent
    state = consultation.page_state()
    await websocket.send_text(json.dumps({"type": "state", "state": state}))
    return state["version"]
