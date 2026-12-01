"""The silence of Alba's span (spec 15.15, ruling 4; R6, R27; V1_LESSONS
1.1, 1.2, 4.2, 4.3 and 4.5): while the server is speaking, each piece of
the page's sound is replaced by silence of the same length, at the one
place where that sound enters a consultation, so the recording's clock
does not move and her voice is in no sound the app keeps or passes on.
Everything here is counted in samples of the microphone's own stream,
never by a clock on the wall.

A span begins when the server hands her sound to the page: from the next
sample on, all is silence. Her speaking ends when the page says ended,
stopped or failed, with the samples it still holds back; when the page
has gone; or when the consultation stops. The tail then follows, exactly
tail_s of samples, cut at the sample. If no word comes, the span ends by
itself after the sound's length, the allowance and the tail, so silence
can never trap a consultation. A piece wholly before the span is never
touched, and no line is ever removed: only her span is taken out.

After the tail the room comes back over a short fade from zero, and the
speech door alone is given a faint steady hush over the span and its
tail, made here from a fixed seed and never from the microphone, so the
transcriber does not start again from dead silence mid-sentence. The
recording and the loudness keep the zeros (mail 3 of run 11a)."""

from __future__ import annotations

import random
from array import array
from dataclasses import dataclass

# A draft of run 11a, not yet measured: the page must begin her sound within 1.5 s of the hand-over (the review of the
# plan, point 3) and stops it by its own timer at its length, so 2.0 s covers that and the pieces the page held back.
ALLOWANCE_S = 2.0
# Drafts of the details of run 11a, the owner's to change: the tail is the sound check's figure, never under its
# floor (v1's 0.3 s); a check passes only with a tail at or under the ceiling.
TAIL_FLOOR_S = 0.3
TAIL_CEILING_S = 1.5
# The page's longest wait before her sound begins; past it the page does not play and says failed (review, point 3).
START_LIMIT_S = 1.5
# Drafts of run 11a, from its trial on the bench of proof two (s14, eleven spans, tail 0.3 s, both speech choices; the
# fade of 100 ms lost fewer words than 30 ms, and with the hush fewer than the baseline): the fade after the tail; the
# hush's level, the 10th centile of the 50 ms frames of that acted recording; its seed, so the hush is the same each time.
FADE_S = 0.1
HUSH_DB = -43.0
HUSH_SEED = 11


def tail_of(measured_s: float | None) -> float:
    """The tail used: the check's figure, held at least at the floor."""
    return max(TAIL_FLOOR_S, float(measured_s or 0.0))


@dataclass
class Span:
    n: int
    start: int                 # the first sample of silence
    by_itself: int             # the sample at which it ends if no word comes
    tail: int                  # samples of the tail
    end: int | None = None     # the sample at which the silence ends, once her speaking has ended


@dataclass(frozen=True)
class Closed:
    """A span whose silence has ended: at which sample, and whether by itself."""
    n: int
    start: int
    silence_to: int
    by_itself: bool


class Silence:
    """The spans of one consultation's microphone stream. One span at a time."""

    def __init__(self, rate: int, fade_s: float = 0.0, hush_db: float | None = None):
        """The consultation gives FADE_S and HUSH_DB; without them, only the zeros (the bench's plain replay)."""
        self.rate = int(rate)
        self.fade = round(fade_s * self.rate)           # samples over which the room comes back from zero
        self.fade_from: int | None = None               # the sample where the last span's silence ended
        self.hush = None if hush_db is None else 32768 * 10 ** (hush_db / 20)
        self._noise = random.Random(HUSH_SEED)
        self.received = 0                 # samples that have passed the place
        self.span: Span | None = None
        self.silenced = 0                 # samples replaced, over the whole consultation
        self.closed: list[Closed] = []    # spans ended since the last look, for the record

    def seconds(self, samples: int) -> float:
        return samples / self.rate

    def begin(self, n: int, sound_s: float, tail_s: float) -> int:
        """The hand-over: silence from the next sample. The span's first sample."""
        if self.span is not None:
            raise RuntimeError("a span is open")
        tail = round(tail_s * self.rate)
        self.span = Span(n, self.received, self.received + round((sound_s + ALLOWANCE_S) * self.rate) + tail, tail)
        return self.received

    def end_speaking(self, held: int = 0) -> int | None:
        """Her speaking has ended: the tail follows the samples received and
        those the page still holds back. The sample at which the silence
        ends, or None when no span is open or its end is set already."""
        span = self.span
        if span is None or span.end is not None:
            return None
        span.end = min(self.received + max(0, int(held)) + span.tail, span.by_itself)
        if span.end <= self.received:
            self._close(span.end, by_itself=False)
        return span.end

    def apply(self, pcm: bytes) -> bytes:
        """One piece: the samples inside the span made silent, cut at the
        sample, then the fade after it; the rest untouched."""
        return self.apply_both(pcm)[0]

    def apply_both(self, pcm: bytes) -> tuple[bytes, bytes]:
        """One piece, twice: what the recording and the loudness keep, and
        what the speech door is given (the same, with the hush where the
        kept piece is silenced, fading out as the room fades in)."""
        n = len(pcm) // 2
        first, last = self.received, self.received + n
        self.received = last
        span = self.span
        lo = hi = first
        if span is not None and n:
            limit = span.end if span.end is not None else span.by_itself
            lo, hi = max(first, span.start), min(last, limit)
            if hi > lo:
                a, b = 2 * (lo - first), 2 * (hi - first)
                pcm = pcm[:a] + bytes(b - a) + pcm[b:]
                self.silenced += hi - lo
            if last >= limit:
                self._close(limit, by_itself=span.end is None)
        fading = self._fading(first, last)
        if fading[1] <= fading[0] and (self.hush is None or hi <= lo):
            return pcm, pcm
        kept = array("h")
        kept.frombytes(pcm)
        for k in range(*fading):
            kept[k - first] = int(kept[k - first] * (k - self.fade_from + 1) / self.fade)  # the last zero is the stored end
        door = array("h", kept)
        if self.hush is not None:
            for k in range(lo, hi):
                door[k - first] = self._hush_sample(0.0, 1.0)
            for k in range(*fading):
                if not lo <= k < hi:                   # a new span inside the fade keeps its hush alone
                    door[k - first] = self._hush_sample(door[k - first], 1 - (k - self.fade_from + 1) / self.fade)
        return kept.tobytes(), door.tobytes()

    def _fading(self, first: int, last: int) -> tuple[int, int]:
        """The samples of this piece inside the fade after the last span, as a range."""
        if not self.fade or self.fade_from is None:
            return first, first
        lo, hi = max(first, self.fade_from), min(last, self.fade_from + self.fade)
        return (lo, hi) if hi > lo else (first, first)

    def _hush_sample(self, under: float, share: float) -> int:
        return max(-32768, min(32767, round(under + self._noise.gauss(0.0, self.hush) * share)))

    def _close(self, at: int, by_itself: bool) -> None:
        span, self.span = self.span, None
        self.fade_from = at
        self.closed.append(Closed(span.n, span.start, at, by_itself))

    def stop(self) -> None:
        """The consultation stops: an open span closes where the recording ends."""
        if self.span is not None:
            if self.span.end is None:
                self.span.end = self.received
            self._close(self.received, by_itself=False)

    def take_closed(self) -> list[Closed]:
        closed, self.closed = self.closed, []
        return closed
