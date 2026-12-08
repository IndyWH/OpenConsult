"""What the stand-in hears and when it answers (the details of run 11b, the
plan review's point 7c), from the live page's state alone, with no sound.

Its own lines are known by time first: a final line is its own only when
it began within one of its replies' sound and the allowance after, and
holds half its words in that reply or three in a row of it. A line that
began after a reply's sound and the allowance is the doctor's, whatever
words it holds. A line's start is placed on the wall clock by the least
delay seen between a line's end and its arrival.

It answers the doctor's lines gathered since its last reply once the page
shows none of his words still being written (the partial empty) and
nothing on the page has changed for QUIET_S; Alba's question once her
silence has ended and AFTER_ALBA_S more; never her telling, and never a
question she was stopped in. While he speaks the page changes about once
a second, so a quiet alone is met in mid-line; the partial empties only
when his last words are final (run 11b, gate 3). From the moment the page
says she is speaking until her silence has ended and AFTER_ALBA_S more,
it begins no answer at all (ruling 39): a line of his made final then
goes with her question, in the order they stand on the page, as one turn;
when her question was stopped, his lines wait for his own rule.

With its ear on the room (mail 16): once the ear has heard a voice not its
own since its last answer, the second of the page's quiet gives way to the
room's quiet for ROOM_QUIET_S; the page must still show none of his words
being written. With no ear, or an ear that heard nothing of him, it waits
as above.

Lines that hold no word, a mark alone, make no turn (mail 19): they wait
for a line of his with words, and go with it."""

from __future__ import annotations

from dataclasses import dataclass, field

from openconsult.alba import words as alba_words
from openconsult.speech.matching import normalise

ALLOWANCE_S = 6.0         # draft: a reply's own line may begin this long after its sound ended
QUIET_S = 1.0             # draft: the wait after the page last changed, with none of his words still being written
AFTER_ALBA_S = 0.3        # draft: the wait after her silence ends before answering her question
ROOM_QUIET_S = 0.5        # draft: with the ear, the room quiet this long after a voice not its own
BEFORE_SOUND_S = 0.5      # a line placed a little before its sound began, by the clock's rounding


@dataclass
class Spoken:
    """One reply it spoke: its words and the wall times of its sound."""
    words: list[str]
    began: float
    ended: float | None = None


@dataclass
class Turn:
    """What it answers: the doctor's lines (numbers and words) and Alba's question, in order."""
    lines: list[int] = field(default_factory=list)
    texts: list[str] = field(default_factory=list)
    starts: list[float] = field(default_factory=list)    # each text's place on the page, in the recording's seconds
    alba: bool = False
    last_final_at: float | None = None

    def doctor(self) -> str:
        return " ".join(self.texts)


def three_in_a_row(line: list[str], reply: list[str]) -> bool:
    runs = {tuple(reply[k:k + 3]) for k in range(len(reply) - 2)}
    return any(tuple(line[k:k + 3]) in runs for k in range(len(line) - 2))


def words_match(line: list[str], reply: list[str]) -> bool:
    if not line:
        return False
    shared = sum(1 for w in line if w in set(reply))
    return shared * 2 >= len(line) or three_in_a_row(line, reply)


class Ears:
    """Fed the page's state with the wall time it came; says when to answer."""

    def __init__(self, allowance_s: float = ALLOWANCE_S, quiet_s: float = QUIET_S, after_alba_s: float = AFTER_ALBA_S,
                 room_quiet_s: float = ROOM_QUIET_S):
        self.allowance_s, self.quiet_s, self.after_alba_s = allowance_s, quiet_s, after_alba_s
        self.room_quiet_s = room_quiet_s
        self.room = None                          # the ear, when it listens: its listening and last_voice_at
        self.answered_at: float | None = None     # the wall time of its last turn taken
        self.spoken: list[Spoken] = []
        self.seen: set[int] = set()
        self.alba_seen: set[int] = set()
        self.offset: float | None = None         # wall time minus the recording's time, least seen
        self.pending = Turn()
        self.last_change: float | None = None
        self.partial = None
        self.alba_quiet_since: float | None = None
        self.alba_waiting: list[dict] = []
        self.own: list[int] = []                  # the numbers of its own lines, never answered
        self.conversation: list[tuple[str, str]] = []

    # -------------------------------------------------------------- hearing

    def place(self, start_s: float) -> float | None:
        return None if self.offset is None else start_s + self.offset

    def is_own(self, line: dict) -> bool:
        began = self.place(float(line.get("start") or 0.0))
        heard = normalise(line.get("text") or "")
        for reply in self.spoken:
            ended = reply.ended if reply.ended is not None else float("inf")
            if began is not None and reply.began - BEFORE_SOUND_S <= began <= ended + self.allowance_s \
                    and words_match(heard, reply.words):
                return True
        return False

    def hear(self, state: dict, now: float) -> None:
        transcript = state.get("transcript") or {}
        for line in transcript.get("lines") or []:
            if line.get("end") is not None:
                gap = now - float(line["end"])
                self.offset = gap if self.offset is None else min(self.offset, gap)
        for line in transcript.get("lines") or []:
            n = line.get("n")
            if n in self.seen:
                continue
            self.seen.add(n)
            self.last_change = now
            if self.is_own(line):
                self.own.append(n)
                continue
            self.pending.lines.append(n)
            self.pending.texts.append(line.get("text") or "")
            self.pending.starts.append(float(line.get("start") or 0.0))
            self.pending.last_final_at = now
        if transcript.get("partial") != self.partial:
            self.partial = transcript.get("partial")
            self.last_change = now
        self._hear_alba(state.get("alba") or {}, now)

    def _hear_alba(self, alba: dict, now: float) -> None:
        speaking = alba.get("speaking")
        if speaking is not None:
            self.alba_quiet_since = None
        elif self.alba_quiet_since is None:
            self.alba_quiet_since = now
        for entry in alba.get("said") or []:
            n = entry.get("n")
            if n in self.alba_seen or entry.get("label") != alba_words.ALBA_ASKED:
                continue                                   # her telling is never answered
            if speaking is not None and speaking.get("span") == entry.get("span"):
                continue                                   # still speaking: judged when her span has ended
            self.alba_seen.add(n)
            if entry.get("mark"):
                continue                                   # a question she was stopped in is not answered
            self.alba_waiting.append(entry)

    # ------------------------------------------------------------- answering

    def due(self, now: float, speaking: bool) -> Turn | None:
        """The turn to answer now, or None. Never while its own voice speaks, nor while she speaks and the margin
        after her silence."""
        if speaking or self.alba_quiet_since is None or now - self.alba_quiet_since < self.after_alba_s:
            return None
        if self.alba_waiting:
            # His lines made final while she spoke go with her question, one turn, in the order they stand on the page.
            placed = list(zip(self.pending.starts, self.pending.texts))
            placed += [(float(entry.get("began_s") or 0.0), entry.get("words") or "") for entry in self.alba_waiting]
            placed.sort(key=lambda item: item[0])
            self.pending.starts, self.pending.texts = [s for s, _ in placed], [t for _, t in placed]
            self.pending.alba, self.alba_waiting = True, []
            return self._take(now)
        if self.pending.lines and self._holds_a_word() and not self.partial and self._quiet(now):
            return self._take(now)
        return None

    def _holds_a_word(self) -> bool:
        # A line of a mark alone is never a turn of his, whoever spoke it: it waits, and goes with his next line.
        return any(normalise(text) for text in self.pending.texts)

    def _quiet(self, now: float) -> bool:
        room = self.room
        if room is not None and room.listening and room.last_voice_at is not None \
                and (self.answered_at is None or room.last_voice_at > self.answered_at):
            return now - room.last_voice_at >= self.room_quiet_s
        return self.last_change is not None and now - self.last_change >= self.quiet_s

    def _take(self, now: float | None = None) -> Turn:
        turn, self.pending = self.pending, Turn()
        self.answered_at = now
        return turn

    def spoke(self, reply: str, began: float) -> Spoken:
        spoken = Spoken(normalise(reply), began)
        self.spoken.append(spoken)
        return spoken

    def answered(self, turn: Turn, reply: str | None) -> None:
        """The turn joins the conversation the model reads next, with the reply it spoke, or alone when the call failed."""
        self.conversation.append(("doctor", turn.doctor()))
        if reply:
            self.conversation.append(("patient", reply))
