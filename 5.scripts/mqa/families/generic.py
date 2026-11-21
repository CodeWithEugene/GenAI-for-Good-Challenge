"""Fallback for source sets no toolkit claims: show guide text and a schema preview of each file."""
import csv
import json

from ..core import Question, Retrieval, Sources

TEXT = (".txt", ".md", ".json", ".csv", ".geojson", ".xml", ".html")


def match(q: Question) -> bool:
    return True


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    for sid in S.ids:
        name, path = S.name(sid), S.path(sid)
        low = name.lower()
        if low.endswith((".txt", ".md")) and path.stat().st_size < 6000:
            R.note(f"{name} [{R.ev(sid, 'whole file', f'guidance in {name}')}]: {path.read_text(errors='replace')[:3000]}")
        elif low.endswith(".csv"):
            with open(path, encoding="utf-8-sig", errors="replace", newline="") as f:
                rows = [r for _, r in zip(range(4), csv.reader(f))]
            R.fact(f"{name} [{R.ev(sid, 'header row', f'columns of {name}')}]: columns {rows[0]}; first rows {rows[1:]}")
        elif low.endswith((".json", ".geojson")) and path.stat().st_size < 3_000_000:
            data = json.loads(path.read_text(errors="replace"))
            keys = list(data)[:20] if isinstance(data, dict) else f"list of {len(data)}"
            R.fact(f"{name} [{R.ev(sid, 'top level', f'structure of {name}')}]: top-level {keys}")
        else:
            R.fact(f"{name}: {path.stat().st_size} bytes, not parsed by the generic reader")
