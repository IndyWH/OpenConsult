"""Alba's words on the pages (spec 15.15, ruling 4; R6; the details of
run 11a, Her words on the pages): each thing she said stands at its place
by time, as hers, in a look of its own and with no line number; on the
player the silence where she spoke is marked as hers. Computed here and
run by tests; the pages only show it. Nothing here is a line of the
transcript: no number, no speaker, no place a citation or a choice can
take."""

from __future__ import annotations

from openconsult.alba import words
from openconsult.alba.said import ENDED, FAILED, STOPPED, TELLING


def mark_of(row: dict) -> str | None:
    """What the pages say beside a part that did not play to its end: so a
    question she never finished, or never began, is not read as asked."""
    how = row["how"]
    if how is None or how == ENDED or (row["kind"] == TELLING and row["told"] == 1):
        return None                                   # speaking still, or played to its end
    if how == STOPPED:
        return words.STOPPED_BY_YOU if row["cut_s"] is not None else words.NOT_REACHED
    if how == FAILED:
        return words.NOT_PLAYED.format(reason=row["failure"] or "")
    return words.CUT_SHORT                            # the page went, never said, or the consultation stopped


def entries_of(rows: list[dict]) -> list[dict]:
    """Her rows as the pages show them, in order."""
    return [{"n": row["n"], "span": row["span"], "label": words.ALBA_SAID if row["kind"] == TELLING else words.ALBA_ASKED,
             "words": row["words"], "began_s": row["began_s"] + (row["offset_s"] or 0.0), "mark": mark_of(row)} for row in rows]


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


def for_review(said, consultation_id: int, turns: list[dict], player: dict) -> dict:
    """Her words at their place by time, never a line, and her silences
    marked on the player's strip (15.15, ruling 4): what the review page adds."""
    rows = said.of(consultation_id) if said is not None else []
    before, after = placed(entries_of(rows), turns)
    player["alba"] = player_spans(rows)
    return {"alba_before": before, "alba_after": after, "alba_words": words}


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
