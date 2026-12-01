"""Made parts for the tests of Alba (run 11a): a voice that answers at once
with a tone of a known length for each text, and a live consultation
with her part attached and a panel of made questions. No Piper, no sound."""

from __future__ import annotations

from openconsult.alba.said import Said
from openconsult.alba.speaking import Speaking
from openconsult.alba.voice import Sound
from openconsult.consult.passes import Panel

RATE = 22050
CHECK = {"id": 1, "speaker": "Made speaker", "microphone": "Made microphone", "tail_s": 0.5}
QUESTIONS = ["Where exactly is the pain?", "Ask about reflux. Any burning?", "Has anyone said you had unstable angina?",
             "Does the pain spread to your arm?"]
DIFFERENTIALS = [{"condition": "Unstable angina", "likelihood": "possible", "rationale": "made"}]


class MadeVoice:
    """Alba's door with a made worker: 0.1 s of sound for each word, made at once."""

    installed = True

    def __init__(self, state="ready", fail=False):
        self.state, self.reason, self.fail = state, None, fail
        self.spoken: list[str] = []
        self.stamp = {"piper": "made", "sha256": "made", "revision": "made"}

    def start(self):
        self.state = "ready"

    def ready(self):
        return None if self.state == "ready" else "made: not ready"

    def speak(self, text):
        self.spoken.append(text)
        if self.fail:
            self.state, self.reason = "failed", "made: the worker died"
            return Sound(False, error="Alba's voice stopped: made: the worker died")
        n = round(0.1 * len(text.split()) * RATE)
        return Sound(True, b"\x10\x00" * n, RATE, 0.01)

    def close(self):
        self.state = "stopped"


def attach(room, voice=None, voice_on=True, check=CHECK, devices=True, questions=QUESTIONS, clock=None):
    """Her part on the room's consultation, the capture begun, a panel of pass 1 shown."""
    c = room.consultation
    voice = voice or MadeVoice()
    c.alba = Speaking(c, voice, Said(room.db), voice_on, check)
    show(c, 1, questions)
    return c, voice


def show(c, n, questions, differentials=DIFFERENTIALS):
    c.passes.panel = Panel(n, list(differentials), list(questions), [])
    c.passes.shown[n] = (list(questions), [d["condition"] for d in differentials])


def ready(c, devices=True):
    from tests.test_live import CAPTURE
    c.begin_sound(CAPTURE)
    if devices:
        c.alba.devices_from(CHECK["speaker"], CHECK["microphone"])
