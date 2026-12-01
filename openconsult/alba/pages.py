"""Alba's words on the pages (spec 15.15, ruling 4; R6; the details of
run 11a, Her words on the pages): each thing she said stands at its place
by time, as hers, in a look of its own and with no line number; on the
player the silence where she spoke is marked as hers. Computed here and
run by tests; the pages only show it. Nothing here is a line of the
transcript: no number, no speaker, no place a citation or a choice can
take."""

from __future__ import annotations

from openconsult.alba import words
from openconsult.alba.said import STOPPED, TELLING


def entries_of(rows: list[dict]) -> list[dict]:
    """Her rows as the pages show them, in order."""
    return [{"n": row["n"], "span": row["span"], "label": words.ALBA_SAID if row["kind"] == TELLING else words.ALBA_ASKED,
             "words": row["words"], "began_s": row["began_s"] + (row["offset_s"] or 0.0),
             "stopped": row["how"] == STOPPED and row["cut_s"] is not None} for row in rows]


def placed(entries: list[dict], turns: list[dict]) -> tuple[dict, list]:
    """Each entry before the first turn whose first line starts after it,
    by turn number; those after every turn, apart."""
    before: dict[int, list] = {}
    after = []
    for entry in entries:
        found = next((turn for turn in turns if turn["lines"] and (turn["lines"][0]["start_s"] or 0.0) > entry["began_s"]), None)
        if found is None:
            after.append(entry)
        else:
            before.setdefault(found["number"], []).append(entry)
    return before, after


def player_spans(rows: list[dict]) -> list[dict]:
    """One mark on the player for each span: from the hand-over to the end
    of its silence, with her words as its title."""
    spans: dict[int, dict] = {}
    for row in rows:
        span = spans.setdefault(row["span"], {"start_s": row["began_s"], "end_s": None, "words": []})
        span["words"].append(f"{words.ALBA_SAID if row['kind'] == TELLING else words.ALBA_ASKED}: {row['words']}")
        end = row["silence_to_s"] if row["silence_to_s"] is not None else row["ended_s"]
        if end is not None:
            span["end_s"] = max(span["end_s"] or 0.0, end)
    return [{"start_s": s["start_s"], "end_s": s["end_s"], "title": " ".join(s["words"])} for s in spans.values()
            if s["end_s"] is not None]
