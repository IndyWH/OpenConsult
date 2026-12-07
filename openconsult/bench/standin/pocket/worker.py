"""The stand-in's voice worker (spec 15.15, ruling 36; the details of run
11b): one long-lived process, Pocket TTS loaded once on the processor from
the two open files without voice cloning, by their paths alone, with the
network off; one saved voice of the cast, given as a path. Run by the
bench with the environment's own Python; the bench never imports it, and
it never imports the bench: they share only the frames.

Requests and replies, one reply to each:
    speak {text}  -> started          the sound is made in a thread of its own, piece by piece
    next          -> piece {samples} with 16-bit PCM, one channel, as payload; or done {samples, make_s, first_s}
    ping          -> pong
Before any request one unsolicited frame: ready {pocket_tts, sha256 (of the
weights loaded), voice_sha256, rate, load_s, cores, threads, gated_open},
or error {fatal: true, message} before exit. On Linux with a hybrid
processor it pins itself to the efficiency cores, so the app's speech
worker and the page keep the others. The log never holds a text that was sent."""

from __future__ import annotations

import hashlib
import importlib.metadata
import os
import queue
import sys
import threading
import time
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(HERE))), "speech", "common"))

from frames import read_frame, write_frame  # noqa: E402

EFFICIENCY_CORES = "/sys/devices/cpu_atom/cpus"
THREADS = 4
GATED = "models--kyutai--pocket-tts/"           # the gated repository's folder in a hub cache: never open here
DONE = object()


def sha256_of(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def cores_of(text: str) -> set[int]:
    found = set()
    for part in text.strip().split(","):
        if "-" in part:
            low, high = part.split("-")
            found.update(range(int(low), int(high) + 1))
        elif part:
            found.add(int(part))
    return found


def pin() -> str:
    """The efficiency cores where the processor names them, else all."""
    try:
        with open(EFFICIENCY_CORES) as fh:
            text = fh.read().strip()
        os.sched_setaffinity(0, cores_of(text))
        return f"efficiency cores {text}"
    except (OSError, ValueError, AttributeError):
        return "all cores"


def open_config(weights: str, folder: str) -> str:
    """The wheel's English config with its two hf:// paths replaced by the two
    local files, written beside the weights: nothing is left for the wheel to fetch."""
    import yaml
    import pocket_tts
    source = os.path.join(os.path.dirname(pocket_tts.__file__), "config", "english.yaml")
    with open(source, encoding="utf-8") as fh:
        config = yaml.safe_load(fh)
    config["weights_path"] = os.path.join(weights, "model.safetensors")
    config.pop("weights_path_without_voice_cloning", None)
    config["flow_lm"]["lookup_table"]["tokenizer_path"] = os.path.join(weights, "tokenizer.json")
    target = os.path.join(folder, "english-open.yaml")
    with open(target, "w", encoding="utf-8") as fh:
        yaml.safe_dump(config, fh)
    return target


def gated_open() -> list[str]:
    """Any file of the gated repository this process holds open or mapped: none, as the proof."""
    seen = set()
    for line in open("/proc/self/maps").read().splitlines() if os.path.exists("/proc/self/maps") else []:
        if GATED in line:
            seen.add(line.split()[-1])
    for fd in os.listdir("/proc/self/fd") if os.path.isdir("/proc/self/fd") else []:
        try:
            target = os.readlink(f"/proc/self/fd/{fd}")
        except OSError:
            continue
        if GATED in target:
            seen.add(target)
    return sorted(seen)


class Speaker:
    """One text at a time, made in a thread of its own into a queue of pieces."""

    def __init__(self, model, state):
        self.model, self.state = model, state
        self.pieces: queue.Queue = queue.Queue()
        self.stats: dict = {}

    def begin(self, text: str) -> None:
        self.pieces = queue.Queue()
        threading.Thread(target=self._make, args=(text, self.pieces), daemon=True).start()

    def _make(self, text: str, pieces: queue.Queue) -> None:
        import torch
        started, first, samples = time.perf_counter(), None, 0
        try:
            for chunk in self.model.generate_audio_stream(self.state, text):
                if first is None:
                    first = time.perf_counter() - started
                pcm = (chunk.clamp(-1, 1) * 32767).to(torch.int16).numpy().tobytes()
                samples += len(pcm) // 2
                pieces.put(pcm)
        except Exception as exc:  # noqa: BLE001 - said in the done frame, the worker goes on
            traceback.print_exc(file=sys.stderr)
            self.stats = {"error": f"{type(exc).__name__}: {exc}"[:300]}
        else:
            self.stats = {}
        self.stats.update({"samples": samples, "make_s": round(time.perf_counter() - started, 4),
                           "first_s": round(first, 4) if first is not None else None})
        pieces.put(DONE)


def serve(inp, out, speaker: Speaker) -> int:
    while True:
        frame = read_frame(inp)
        if frame is None:
            return 0
        header, _ = frame
        kind = header.get("type")
        if kind == "ping":
            write_frame(out, {"type": "pong"})
        elif kind == "speak":
            speaker.begin(str(header.get("text") or ""))
            write_frame(out, {"type": "started"})
        elif kind == "next":
            piece = speaker.pieces.get()
            if piece is DONE:
                write_frame(out, {"type": "done", **speaker.stats})
            else:
                write_frame(out, {"type": "piece", "samples": len(piece) // 2}, piece)
        else:
            write_frame(out, {"type": "error", "fatal": False, "message": f"unknown request {kind!r}"})


def main(argv: list[str]) -> int:
    out = os.fdopen(os.dup(1), "wb")
    os.dup2(2, 1)
    sys.stdout = sys.stderr
    inp = sys.stdin.buffer
    weights = argv[argv.index("--weights") + 1]
    voice = argv[argv.index("--voice") + 1]
    started = time.perf_counter()
    try:
        if not voice.endswith(".safetensors"):
            raise ValueError("a voice is a saved voice file (.safetensors), never a recording")
        cores = pin()
        import torch
        from pocket_tts import TTSModel
        torch.set_num_threads(THREADS)
        model = TTSModel.load_model(config=open_config(weights, os.path.dirname(weights.rstrip("/"))))
        model.has_voice_cloning = False                     # the open weights: no voice is ever made from a recording here
        state = model.get_state_for_audio_prompt(voice)
        model.generate_audio(state, "Good morning, doctor.")    # the first call is slower
    except Exception as exc:  # noqa: BLE001 - reported to the bench, then exit
        traceback.print_exc(file=sys.stderr)
        write_frame(out, {"type": "error", "fatal": True, "message": f"could not load the voice: {type(exc).__name__}: {exc}"[:500]})
        return 1
    write_frame(out, {"type": "ready", "pocket_tts": importlib.metadata.version("pocket-tts"),
                      "sha256": sha256_of(os.path.join(weights, "model.safetensors")), "voice_sha256": sha256_of(voice),
                      "rate": int(model.sample_rate), "load_s": round(time.perf_counter() - started, 2), "cores": cores,
                      "threads": THREADS, "gated_open": gated_open()})
    return serve(inp, out, Speaker(model, state))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
