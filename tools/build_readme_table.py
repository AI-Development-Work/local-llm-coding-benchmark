#!/usr/bin/env python3
"""Rewrite the results table in README.md from rows.json.

Usage: python3 tools/build_readme_table.py
Only the text between the two marker comments in README.md is replaced,
so running it twice gives no diff. Rows are ordered like the page:
model, quant, engine, date (numeric-aware, case-insensitive).
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- RESULTS-TABLE-START -->", "<!-- RESULTS-TABLE-END -->"
FLAGS = {  # same footnotes as the page
    "T": "thinking could not be turned off (lowest reasoning setting used)",
    "P": "hardware speed reduced during the run, times not comparable",
    "E": "most failures were malformed diff edits",
}


def key(r):
    """Natural sort key, matching the page's Intl.Collator numeric ordering."""
    # the em dash (no quant / no engine) sorts first, as in the browser's collator
    nat = lambda s: [int(t) if t.isdigit() else t.lower().replace("\u2014", " ") for t in re.split(r"(\d+)", s)]
    return (nat(r["m"]), nat(r["q"]), nat(r["e"]), r["d"])


def note(r):
    parts = [r["n"]] if r.get("n") else []
    if r.get("f") in FLAGS:
        parts.append(FLAGS[r["f"]])
    if r.get("o"):
        parts.append("older settings (Nov 2026, temperature 0)")
    return "; ".join(parts)


def table(rows):
    head = ("| Model | Quant | Engine | GPUs | Solved / 225 | % | First try | Mean tries "
            "| Median s | Mean s | Date | Note |\n|---|---|---|---|---|---|---|---|---|---|---|---|")
    lines = [head]
    for r in sorted(rows, key=key):
        g = "not recorded" if r["g"] is None else r["g"]
        lines.append(f"| {r['m']} | {r['q']} | {r['e']} | {g} | {r['s']} | {r['p']:g} | {r['t1']} "
                     f"| {r['mt']:g} | {r['md']:g} | {r['mn']:g} | {r['d']} | {note(r)} |")
    return "\n".join(lines)


def main():
    rows = json.loads((ROOT / "rows.json").read_text())
    readme = ROOT / "README.md"
    text = readme.read_text()
    a, b = text.index(START) + len(START), text.index(END)
    readme.write_text(text[:a] + "\n" + table(rows) + "\n" + text[b:])


if __name__ == "__main__":
    main()
