"""The measurement of the answer lost after Alba's first question (spec
15.15; the details of run 11b, mend two). One silence of a given length,
her counting voice cut or repeated to fill it, ending a given time before
a known start of the patient's speech, in a cut of a banked recording that
is the same for every length and every start; and the same cut without her.
The microphone passes through the app's own Silence, as Consultation.sound
passes the page's pieces. Scored from the stored results alone: the
patient's words of the first seconds after the silence, lost live and at
Stop against the cut without her; where the first line after the silence
starts; the lines that hold no word of the script; and the marks of R6 of
the second proof. Nothing here proposes or makes a mend."""

from __future__ import annotations

from array import array

from openconsult.alba.silence import Silence
from openconsult.bench.speech import alba_wire
from openconsult.bench.speech.pages import build_page, live_pieces, stop_pieces
from openconsult.bench.speech.reference import Reference
from openconsult.speech.selftest import PIECE_S

# Drafts of run 11b, set before any run (the plan, item 3).
WINDOW_S = 6.0          # the patient's words counted: the first six seconds after the silence ends
CUT_BEFORE_S = 54.6     # the cut begins this long before the patient's onset ...
CUT_AFTER_S = 20.0      # ... and ends this long after it


def fill(her: array, n: int) -> array:
    """Her counting voice, repeated whole as often as it fits, then cut at the sample, to n samples."""
    out = array("h")
    while len(out) < n and her:
        out.extend(her[:n - len(out)])
    return out


def cut_of(pcm: bytes, rate: int, onset_s: float) -> tuple[bytes, float, float]:
    """The cut of a recording around the onset, and where it begins and ends in the recording."""
    first = max(0, round((onset_s - CUT_BEFORE_S) * rate))
    last = min(len(pcm) // 2, round((onset_s + CUT_AFTER_S) * rate))
    return pcm[2 * first:2 * last], first / rate, last / rate


def hand_of(onset_in_cut_s: float, after_s: float, silence_s: float) -> float:
    """The hand-over, on the boundary of a piece as the page's pieces arrive, nearest to a silence of silence_s
    that ends after_s before the onset."""
    return max(0.0, round((onset_in_cut_s - after_s - silence_s) / PIECE_S) * PIECE_S)


def gap_silenced(mic: array, rate: int, hand_s: float, silence_to_s: float, tail_s: float) -> tuple[bytes, list[dict]]:
    """The microphone's pieces through the app's own Silence: the span begun at the hand-over, her speaking ended
    with the samples the page still holds, so the silence ends at silence_to_s to the sample."""
    silence = Silence(rate)
    piece_n = round(PIECE_S * rate)
    hand, speak_end = round(hand_s * rate), round((silence_to_s - tail_s) * rate)
    span = {"n": 1, "handed_s": round(hand / rate, 3), "ended_s": None, "silence_to_s": None}
    out, raw = bytearray(), mic.tobytes()
    for first in range(0, len(mic), piece_n):
        if first == hand:
            silence.begin(1, (speak_end - hand) / rate, tail_s)
        if silence.span is not None and silence.span.end is None and first <= speak_end < first + piece_n:
            silence.end_speaking(speak_end - first)
            span["ended_s"] = round(speak_end / rate, 3)
        out += silence.apply(raw[2 * first:2 * (first + piece_n)])
        for closed in silence.take_closed():
            span["silence_to_s"], span["by_itself"] = round(closed.silence_to / rate, 3), closed.by_itself
    silence.stop()
    for closed in silence.take_closed():
        span["silence_to_s"] = round(closed.silence_to / rate, 3)
    return bytes(out), [span]


def _times(pieces: list[dict], reference: Reference) -> dict[int, float]:
    """Each word of the patient a page holds as heard, by its place in the script, with its time spread evenly
    over its line (as alba_wire.patient_words does at Stop)."""
    page = build_page("page", pieces, reference)
    count: dict[int, int] = {}
    for piece in page.word_piece:
        count[piece] = count.get(piece, 0) + 1
    seen: dict[int, int] = {}
    found = {}
    for word, piece in enumerate(page.word_piece):
        k = seen.get(piece, 0)
        seen[piece] = k + 1
        spoken = page.spoken_of.get(word)
        if page.kind_of.get(word) != "heard" or spoken is None or reference.words[spoken].speaker != "PATIENT":
            continue
        p = pieces[piece]
        found[spoken] = p["start"] + (k + 0.5) / count[piece] * (p["end"] - p["start"])
    return found


def _heard(pieces: list[dict], reference: Reference) -> set[int]:
    page = build_page("page", pieces, reference)
    return {spoken for spoken, word in page.at_spoken.items() if page.kind_of.get(word) == "heard"}


def _made_lines(pieces: list[dict], reference: Reference) -> int:
    """Lines with words that hold no word of the script."""
    page = build_page("page", pieces, reference)
    holding = {page.word_piece[w] for w, kind in page.kind_of.items() if kind == "heard"}
    return sum(1 for n, p in enumerate(pieces) if p["text"].strip() and n not in holding)


def _first_line_after(pieces: list[dict], at_s: float) -> float | None:
    """Where the first line that ends after the silence starts, from the silence's end."""
    after = [p["start"] for p in pieces if p["end"] > at_s and p["text"].strip()]
    return round(min(after) - at_s, 3) if after else None


def score_gap(without: dict, with_alba: dict, reference: Reference) -> dict:
    """The counts of one replay with her, against the same cut without her."""
    alba = with_alba["alba"]
    spans = alba["spans"]
    to_s = spans[0]["silence_to_s"]
    found = {"silence_s": alba["silence_s"], "after_s": alba["after_s"], "tail_s": alba["tail_s"], "silence_to_s": to_s}
    for name, pieces_of in (("live", live_pieces), ("stop", stop_pieces)):
        base, mine = pieces_of(without), pieces_of(with_alba)
        window = {s for s, t in _times(base, reference).items() if to_s <= t < to_s + WINDOW_S}
        heard = _heard(mine, reference)
        found[f"{name}_window_words"] = len(window)
        found[f"{name}_window_lost"] = len(window - heard)
        found[f"{name}_first_line_after_s"] = _first_line_after(mine, to_s)
        found[f"{name}_first_line_after_s_without"] = _first_line_after(base, to_s)
        found[f"{name}_made_lines"] = _made_lines(mine, reference)
        found[f"{name}_made_lines_without"] = _made_lines(base, reference)
        found[f"{name}_number_words_in_spans"] = sum(alba_wire.number_words(p["text"]) for p in mine
                                                     if alba_wire._middle_in(p, spans))
        found[f"{name}_number_words_with"] = sum(alba_wire.number_words(p["text"]) for p in mine)
        found[f"{name}_number_words_without"] = sum(alba_wire.number_words(p["text"]) for p in base)
    by_word = alba_wire.number_words_in_spans_by_word(with_alba, spans)
    if by_word is not None:
        found["stop_number_words_in_spans"] = by_word
    found["not_zero"] = sum(alba["not_zero"])
    found["r6"] = {
        "no number word in a span": found["live_number_words_in_spans"] == 0 and found["stop_number_words_in_spans"] == 0,
        "no more number words than without her": (found["live_number_words_with"] <= found["live_number_words_without"]
                                                  and found["stop_number_words_with"] <= found["stop_number_words_without"]),
        "every sample over a span zero": found["not_zero"] == 0,
    }
    return found
