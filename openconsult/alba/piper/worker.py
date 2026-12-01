"""Alba's voice worker (spec 15.15, rulings 2 and 3; 15.8, ruling 34):
one long-lived process, Piper and the voice loaded once on the processor,
from the data folder, with the network off. Run by the app with the
environment's own Python; the app never imports it, and it never imports
the app: they share only the frames.

Requests and replies, one reply to each:
    speak {text}   -> sound {rate, samples, seconds} with 16-bit PCM, one channel, as payload
    ping           -> pong
Before any request one unsolicited frame: ready {piper, sha256 (of the file
loaded), revision, rate, load_s}, or error {fatal: true, message} before exit.
The voice speaks with the settings of its own .onnx.json: nothing is set
here. Only stderr is free for logging: before any library is imported,
file descriptor 1 is pointed at stderr and the protocol keeps the real
stdout. The log never holds a text that was sent."""

from __future__ import annotations

import hashlib
import importlib.metadata
import os
import sys
import time
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "speech", "common"))

from frames import read_frame, write_frame  # noqa: E402


def sha256_of(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load(voice_path: str):
    from piper import PiperVoice
    return PiperVoice.load(voice_path, use_cuda=False)


def speak(voice, text: str) -> tuple[bytes, int]:
    """The whole text as one run of 16-bit samples, its sentences joined as Piper gives them."""
    chunks = list(voice.synthesize(text))
    rate = chunks[0].sample_rate if chunks else int(voice.config.sample_rate)
    return b"".join(chunk.audio_int16_bytes for chunk in chunks), rate


def serve(inp, out, voice) -> int:
    while True:
        frame = read_frame(inp)
        if frame is None:
            return 0
        header, _ = frame
        kind = header.get("type")
        try:
            if kind == "ping":
                write_frame(out, {"type": "pong"})
            elif kind == "speak":
                started = time.perf_counter()
                pcm, rate = speak(voice, str(header.get("text") or ""))
                write_frame(out, {"type": "sound", "rate": rate, "samples": len(pcm) // 2,
                                  "seconds": round(time.perf_counter() - started, 4)}, pcm)
            else:
                write_frame(out, {"type": "error", "fatal": False, "message": f"unknown request {kind!r}"})
        except Exception as exc:  # noqa: BLE001 - one failed sentence is said, the worker goes on
            traceback.print_exc(file=sys.stderr)
            write_frame(out, {"type": "error", "fatal": False, "message": f"{type(exc).__name__}: {exc}"[:300]})


def main(argv: list[str]) -> int:
    out = os.fdopen(os.dup(1), "wb")
    os.dup2(2, 1)
    sys.stdout = sys.stderr
    inp = sys.stdin.buffer
    voice_path = argv[argv.index("--voice") + 1]
    revision = argv[argv.index("--revision") + 1] if "--revision" in argv else ""
    started = time.perf_counter()
    try:
        voice = load(voice_path)
        speak(voice, "Ready.")                     # the first call is slower
    except Exception as exc:  # noqa: BLE001 - reported to the app, then exit
        traceback.print_exc(file=sys.stderr)
        write_frame(out, {"type": "error", "fatal": True, "message": f"could not load the voice: {type(exc).__name__}: {exc}"[:500]})
        return 1
    write_frame(out, {"type": "ready", "piper": importlib.metadata.version("piper-tts"), "sha256": sha256_of(voice_path),
                      "revision": revision, "rate": int(voice.config.sample_rate),
                      "load_s": round(time.perf_counter() - started, 2)})
    return serve(inp, out, voice)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
