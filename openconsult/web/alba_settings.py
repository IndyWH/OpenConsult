"""The section Alba of Settings (spec 15.15, rulings 6, 10 and 13; 7.3;
R15, R31; the details of run 11a): her voice, on or off, a tick that saves
by itself (15.13, ruling 47); whether the voice is installed, and the
command when it is not; the sound check, on a socket of its own with no
consultation, and the speaker and microphone of the newest check, passed
or failed, with its date (ruling 23). No control for the face and none
for auto mode."""

from __future__ import annotations

import asyncio
import json
from datetime import datetime

from fastapi import APIRouter, Depends, Request, WebSocket, WebSocketDisconnect

from openconsult import words as app_words
from openconsult.alba import environment, words
from openconsult.alba.silence import TAIL_CEILING_S
from openconsult.alba.soundcheck import SoundCheck
from openconsult.web import guards
from openconsult.web.guards import Redirect, parts
from openconsult.web.live import capture_from
from openconsult.web.pages import form_fields

router = APIRouter()


def piper_version() -> str:
    """Piper's version as the voice's environment pins it."""
    for line in (environment.WORKER_FOLDER / "pyproject.toml").read_text(encoding="utf-8").splitlines():
        if "piper-tts==" in line:
            return line.split("==", 1)[1].strip().strip('",')
    return "?"


def press_reason(p) -> str | None:
    """Why the sound check cannot run now, or None (R15)."""
    if not p.voice.installed:
        return words.VOICE_NOT_INSTALLED
    if not p.stored.alba_voice:
        return words.VOICE_OFF
    if p.voice.state == "failed":
        return words.VOICE_STOPPED.format(reason=p.voice.reason)
    if p.logins.consultation_running:
        return words.CHECK_WAITS          # her voice would enter that consultation's recording
    return None


# The sentences the page's script says while a check runs; the result's sentence comes from the app.
SCRIPT_WORDS = ("CHECK_LISTENING", "CHECK_SPEAKING", "CHECK_MEASURING", "CHECK_LINE_LOST", "NOT_TOLD")


def script_words() -> str:
    return json.dumps({name: getattr(words, name) for name in SCRIPT_WORDS}).replace("</", "<\\/")


# The way a kept check failed, as its own sentence of run 11a, where the row alone can tell it whole; a page's
# failure to play or to open the microphone kept no reason, so its row gives the first line alone.
FAILED_WAYS = {"no": lambda row: words.CHECK_NOT_CLEAR, "not_heard": lambda row: words.CHECK_NOT_HEARD,
               "tail_over": lambda row: words.CHECK_TAIL_LONG.format(tail=f"{float(row['tail_s'] or 0):.1f}",
                                                                     ceiling=f"{TAIL_CEILING_S:.1f}")}


def settings_view(p) -> dict:
    """The section shows the newest check, passed or failed, with its date (ruling 23)."""
    newest = p.alba_checks.newest()
    shown = failed = None
    if newest:
        named = {"date": app_words.plain_date(datetime.fromisoformat(newest["at"])), "speaker": newest["speaker"],
                 "microphone": newest["microphone"]}
        if newest["passed"]:
            shown = {"line": words.CHECK_PASSED_ON.format(**named), "not_told": newest["speaker"] == words.NOT_TOLD}
        else:
            way = FAILED_WAYS.get(newest["failure"])
            failed = {"line": words.CHECK_FAILED_ON.format(**named), "way": way(newest) if way else None}
    return {"installed": p.voice.installed, "on": p.stored.alba_voice,
            "installed_line": words.VOICE_IS_INSTALLED.format(voice=environment.VOICE_NAME, version=piper_version()),
            "failed": words.VOICE_STOPPED.format(reason=p.voice.reason) if p.voice.state == "failed" else None,
            "passed": shown, "check_failed": failed, "press_reason": press_reason(p)}


@router.post("/settings/alba-voice")
async def save_voice(request: Request, user=Depends(guards.logged_in)):
    """Her voice on or off. Saved by the page's script when the tick
    changes; with no script by its Save. Switched on, the voice's worker
    starts loading and the page goes to the sound check; switched off, the
    worker stops unless a consultation runs, which holds the voice it
    started with (7.3)."""
    from openconsult.web import routes
    p = parts(request)
    fields = await form_fields(request)
    on = fields.get("voice") == "on"
    if on and not p.voice.installed:
        return routes._settings_page(request, user, ("save-alba-voice", words.VOICE_NOT_INSTALLED))
    if on != p.stored.alba_voice:
        p.stored.set_alba_voice(on)
        p.audit.record("alba.voice", "on" if on else "off")
    if on:
        p.voice.start()
    elif not p.logins.consultation_running:
        p.voice.close()
    keep = fields.get("place") == "keep"
    newest = p.alba_checks.newest()
    if on and (newest is None or not newest["passed"]):
        raise Redirect("/settings?done=alba-check-next" + ("" if keep else "#alba-check"))
    raise Redirect("/settings?done=alba-voice" + ("" if keep else "#alba"))


@router.websocket("/settings/alba/check")
async def check(websocket: WebSocket):
    """The sound check's own line: the microphone's pieces in, her sound
    out, the page's word on the playing and the doctor's answer, then the
    result. Nothing of the sound is kept."""
    if not guards.socket_allowed(websocket) or guards.socket_user(websocket) is None:
        await websocket.close(code=1008)
        return
    p = websocket.app.state.parts
    await websocket.accept()
    state = websocket.app.state
    refusal = press_reason(p) or (words.CHECK_RUNNING if getattr(state, "alba_checking", False) else None)
    if refusal:
        await websocket.send_text(json.dumps({"type": "refused", "sentence": refusal}))
        await websocket.close()
        return
    state.alba_checking = True
    run = SoundCheck(p.voice, p.alba_checks)
    asked = False
    try:
        while True:
            message = await websocket.receive()
            if message["type"] == "websocket.disconnect":
                break
            if message.get("bytes"):
                if run.piece(message["bytes"]):
                    sound = await asyncio.to_thread(run.hand)
                    if sound is not None and sound.ok:
                        await websocket.send_text(json.dumps({"type": "alba", "rate": sound.rate, "sound_s": round(sound.seconds, 3)}))
                        await websocket.send_bytes(sound.pcm)
            else:
                _said(run, message.get("text"))
            if run.awaiting_answer and not asked:
                asked = True
                await websocket.send_text(json.dumps({"type": "ask"}))
            result = run.finish()
            if result is not None:
                p.audit.record("alba.check", "passed" if result["passed"] else f"failed: {p.alba_checks.get(result['check'])['failure']}")
                await websocket.send_text(json.dumps(result))
                break
    except WebSocketDisconnect:
        pass
    finally:
        state.alba_checking = False


def _said(run: SoundCheck, text: str | None) -> None:
    try:
        data = json.loads(text or "")
    except ValueError:
        return
    if not isinstance(data, dict):
        return
    kind = data.get("type")
    if kind == "capture":
        capture = capture_from(data)
        if capture is not None:
            run.begin(capture.rate)
    elif kind == "devices":
        run.devices(data.get("speaker"), data.get("microphone"))
    elif kind == "alba":
        run.page_said(str(data.get("event", "")), data.get("reason"))
    elif kind == "answer":
        run.answered(str(data.get("answer", "")))
