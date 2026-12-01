"""The second proof of R6 (spec 15.15, ruling 4; R6, R27; V1_LESSONS 1.1,
1.2, 4.2, 4.3 and 4.5; the details of run 11a and the review of its plan,
points 4 and 5). A banked recording replayed through a speech choice as if
live, with Alba's counting voice mixed into the microphone's sound at a
fixed list of spans, a made delay and a made tail, then passed through the
app's own Silence before the choice hears it, exactly as Consultation.sound
passes the page's pieces; and the same replay without Alba. Scored from
the stored results alone: no number word of hers in any line whose time
falls in a span, no more number words in the whole transcript than
without her, no sample that is not zero over a span, and the patient's
words counted apart, under a span, in a tail and outside both."""

from __future__ import annotations

import math
from array import array

from openconsult.alba.silence import Silence
from openconsult.bench.speech.pages import build_page, live_pieces, stop_pieces
from openconsult.bench.speech.reference import Reference
from openconsult.speech.loudness import QUIET_DBFS, dbfs, rms_of
from openconsult.speech.matching import normalise
from openconsult.speech.selftest import PIECE_S

# Drafts of run 11a, set before any run (the plan, item 9).
COUNT_WORDS = ("one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten")
NUMBER_GAP_S = 0.2       # silence between her numbers
MADE_DELAY_S = 0.25      # from the page's playing to the microphone
MADE_TAIL_S = 0.5        # the room's hang: her last half second again ...
MADE_TAIL_DB = -12.0     # ... this much quieter, fading to nothing
OUTSIDE_MARK = 0.02      # at most this share of the patient's words outside spans and tails may be lost


def resample(pcm: bytes, from_rate: int, to_rate: int) -> array:
    """16-bit samples from one rate to another, by straight lines between samples."""
    source = array("h")
    source.frombytes(pcm)
    if from_rate == to_rate or not source:
        return source
    n = int(len(source) * to_rate / from_rate)
    out = array("h", bytes(2 * n))
    step = from_rate / to_rate
    last = len(source) - 1
    for i in range(n):
        x = i * step
        k = int(x)
        f = x - k
        a = source[k]
        b = source[k + 1] if k < last else a
        out[i] = int(round(a + (b - a) * f))
    return out


def counting_voice(speak, rate: int) -> tuple[array, list[dict]]:
    """One to ten in her own voice, each number made by itself and set at a
    known sample of the joined sound, at the recording's rate."""
    joined = array("h")
    numbers = []
    for word in COUNT_WORDS:
        sound = speak(word.capitalize() + ".")
        if not sound.ok:
            raise RuntimeError(sound.error)
        clip = resample(sound.pcm, sound.rate, rate)
        numbers.append({"word": word, "start_s": round(len(joined) / rate, 3), "end_s": round((len(joined) + len(clip)) / rate, 3)})
        joined.extend(clip)
        joined.extend(array("h", bytes(2 * round(NUMBER_GAP_S * rate))))
    return joined, numbers


def speech_level(pcm: array, rate: int) -> float:
    """The RMS of the recording's speech: its windows of 0.1 s above the quiet figure."""
    step = round(0.1 * rate)
    loud = [rms_of(pcm[k:k + step]) for k in range(0, len(pcm) - step + 1, step)]
    loud = [r for r in loud if r > 0 and dbfs(r) > QUIET_DBFS]
    return math.sqrt(sum(r * r for r in loud) / len(loud)) if loud else 0.1


def mixed(recording: array, rate: int, at_s: list[float], her: array) -> array:
    """The microphone with her in it: at each hand-over, after the made
    delay, her sound at the level of the recording's speech, then the made
    tail."""
    out = array("h", recording)
    gain = speech_level(recording, rate) / max(1e-9, rms_of(her))
    tail_n = round(MADE_TAIL_S * rate)
    hang = her[-tail_n:]
    tail_gain = gain * 10 ** (MADE_TAIL_DB / 20)
    for t in at_s:
        first = round((t + MADE_DELAY_S) * rate)
        for k, s in enumerate(her):
            i = first + k
            if i < len(out):
                out[i] = max(-32768, min(32767, int(out[i] + s * gain)))
        start = first + len(her)
        for k, s in enumerate(hang):
            i = start + k
            if i < len(out):
                out[i] = max(-32768, min(32767, int(out[i] + s * tail_gain * (1 - k / tail_n))))
    return out


def silenced(mic: array, rate: int, at_s: list[float], sound_s: float, tail_s: float) -> tuple[bytes, list[dict]]:
    """The microphone's pieces through the app's own Silence, in order: each
    span begun at its hand-over and its speaking ended when the page, which
    began her at once, would have said ended; then the tail. Returns what
    the choice and the recording are given, and each span as it closed."""
    kept, _, spans = silenced_both(mic, rate, at_s, sound_s, tail_s)
    return kept, spans


def silenced_both(mic: array, rate: int, at_s: list[float], sound_s: float, tail_s: float,
                  fade_s: float = 0.0, hush_db: float | None = None) -> tuple[bytes, bytes, list[dict]]:
    """As silenced, with the consultation's fade and hush when given: what
    the recording keeps, what the choice is given, and each span."""
    silence = Silence(rate, fade_s, hush_db)
    piece_n = round(PIECE_S * rate)
    hand = {round(t * rate): n for n, t in enumerate(at_s, start=1)}
    ends: dict[int, int] = {}
    spans: dict[int, dict] = {}
    out, door = bytearray(), bytearray()
    raw = mic.tobytes()
    for first in range(0, len(mic), piece_n):
        if first in hand:
            n = hand[first]
            silence.begin(n, sound_s, tail_s)
            ends[n] = first + round(sound_s * rate)
            spans[n] = {"n": n, "handed_s": round(first / rate, 3), "ended_s": None, "silence_to_s": None}
        if silence.span is not None and silence.span.end is None and silence.received >= ends[silence.span.n]:
            spans[silence.span.n]["ended_s"] = round(silence.received / rate, 3)
            silence.end_speaking(0)
        kept, given = silence.apply_both(raw[2 * first:2 * (first + piece_n)])
        out += kept
        door += given
        for closed in silence.take_closed():
            spans[closed.n]["silence_to_s"] = round(closed.silence_to / rate, 3)
            spans[closed.n]["by_itself"] = closed.by_itself
    silence.stop()
    for closed in silence.take_closed():
        spans[closed.n]["silence_to_s"] = round(closed.silence_to / rate, 3)
    return bytes(out), bytes(door), [spans[n] for n in sorted(spans)]


def not_zero(pcm: bytes, rate: int, spans: list[dict]) -> list[int]:
    """For each span, the samples given to the choice and the recording that are not zero, from hand-over to silence's end."""
    samples = array("h")
    samples.frombytes(pcm)
    found = []
    for span in spans:
        a, b = round(span["handed_s"] * rate), round(span["silence_to_s"] * rate)
        found.append(sum(1 for s in samples[a:b] if s))
    return found


# Her numbers as the matching writes them, so "ten" and "10" are one word.
COUNT_NORMS = frozenset(n for word in COUNT_WORDS for n in normalise(word))


def number_words(text: str) -> int:
    return sum(1 for w in normalise(text) if w in COUNT_NORMS)


def _middle_in(piece: dict, spans: list[dict]) -> bool:
    middle = (piece["start"] + piece["end"]) / 2
    return any(s["handed_s"] <= middle <= s["silence_to_s"] for s in spans)


def number_words_in_spans_by_word(result: dict, spans: list[dict]) -> int | None:
    """Number words at Stop whose own time falls in a span, where the choice
    gave its words their times (WhisperX does); None where it gave none. A
    word the choice left without a time goes by its own segment's."""
    segments = result["stop"].get("raw") or []
    if not any("start" in w for seg in segments for w in seg.get("words") or []):
        return None
    found = 0
    for seg in segments:
        for w in seg.get("words") or []:
            timed = w if "start" in w and "end" in w else seg
            found += number_words(w.get("word") or "") if _middle_in(timed, spans) else 0
    return found


def lines_of(result: dict) -> dict[str, list[dict]]:
    """The live lines and the lines at Stop, as the choice gave them."""
    return {"live": live_pieces(result), "stop": [{"start": ln["start"], "end": ln["end"], "text": ln["text"]}
                                                   for ln in result["stop"]["lines"]]}


def where_of(t: float, spans: list[dict]) -> str:
    for s in spans:
        if s["handed_s"] <= t < s["ended_s"]:
            return "under"
        if s["ended_s"] <= t < s["silence_to_s"]:
            return "tail"
    return "outside"


def patient_words(result: dict, reference: Reference) -> list[tuple[int, float]]:
    """Each word of the patient heard at Stop: its place in the script and
    its time, spread evenly over its piece (the choices give no time for a
    word; a draft of run 11a)."""
    pieces = stop_pieces(result)
    page = build_page("stop", pieces, reference)
    count = {}
    for word, piece in enumerate(page.word_piece):
        count[piece] = count.get(piece, 0) + 1
    seen, found = {}, []
    for word, piece in enumerate(page.word_piece):
        k = seen.get(piece, 0)
        seen[piece] = k + 1
        spoken = page.spoken_of.get(word)
        if page.kind_of.get(word) != "heard" or spoken is None or reference.words[spoken].speaker != "PATIENT":
            continue
        p = pieces[piece]
        found.append((spoken, p["start"] + (k + 0.5) / count[piece] * (p["end"] - p["start"])))
    return found


def score(without: dict, with_alba: dict, reference: Reference) -> dict:
    """The marks of one arm and one tail, from the two stored results."""
    alba = with_alba["alba"]
    spans = alba["spans"]
    found = {"tail_s": alba["tail_s"], "spans": len(spans), "not_zero": sum(alba["not_zero"])}
    for name, pieces in lines_of(with_alba).items():
        found[f"{name}_number_words_in_spans"] = sum(number_words(p["text"]) for p in pieces if _middle_in(p, spans))
        found[f"{name}_number_words_with"] = sum(number_words(p["text"]) for p in pieces)
        found[f"{name}_number_words_without"] = sum(number_words(p["text"]) for p in lines_of(without)[name])
        found[f"{name}_words_in_spans"] = sum(len(p["text"].split()) for p in pieces if _middle_in(p, spans))
        found[f"{name}_words_in_spans_without"] = sum(len(p["text"].split()) for p in lines_of(without)[name] if _middle_in(p, spans))
    # At Stop a word goes by its own time where the choice gives one; the count by the whole line's time is kept beside it.
    found["stop_number_words_in_spans_by_line"] = found["stop_number_words_in_spans"]
    by_word = number_words_in_spans_by_word(with_alba, spans)
    found["stop_by_word_time"] = by_word is not None
    if by_word is not None:
        found["stop_number_words_in_spans"] = by_word
    page = build_page("stop", stop_pieces(with_alba), reference)
    heard_with = {spoken for spoken, word in page.at_spoken.items() if page.kind_of.get(word) == "heard"}
    by_place = {"under": [0, 0], "tail": [0, 0], "outside": [0, 0]}
    for spoken, t in patient_words(without, reference):
        place = where_of(t, spans)
        by_place[place][0] += 1
        if spoken not in heard_with:
            by_place[place][1] += 1
    for place, (n, lost) in by_place.items():
        found[f"patient_{place}"] = n
        found[f"patient_{place}_lost"] = lost
        found[f"patient_{place}_lost_share"] = round(lost / n, 4) if n else 0.0
    found["passed"] = {
        "no number word in a span": found["live_number_words_in_spans"] == 0 and found["stop_number_words_in_spans"] == 0,
        "no more number words than without her": (found["live_number_words_with"] <= found["live_number_words_without"]
                                                  and found["stop_number_words_with"] <= found["stop_number_words_without"]),
        "every sample over a span zero": found["not_zero"] == 0,
        "the patient's words outside spans and tails lost at most 2 %": found["patient_outside_lost_share"] <= OUTSIDE_MARK,
    }
    if alba.get("hush_db") is not None:
        # The hush is heard by the choice alone: no more words of lines in a span than without her, live and at Stop (mail 3).
        found["passed"]["no more words in a span than without her, under the hush"] = all(
            found[f"{name}_words_in_spans"] <= found[f"{name}_words_in_spans_without"] for name in ("live", "stop"))
    return found
