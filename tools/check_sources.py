#!/usr/bin/env python3
"""Check every older-protocol row, time-to-solution row and engine fact against the archived repo.

Usage: python3 tools/check_sources.py PATH_TO_ARCHIVED_REPO_CLONE [BASE_GIT_REF]
Exits non-zero on any mismatch. With BASE_GIT_REF (for example main) it also checks
that every row that existed there is unchanged in rows.json.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
src_dir = Path(sys.argv[1])
files = {}
errors = []


def line(ref):
    f, n = ref.split(":")
    if f not in files:
        files[f] = (src_dir / f).read_text().splitlines()
    return files[f][int(n) - 1]


def bad(msg):
    errors.append(msg)


rows = json.loads((ROOT / "rows.json").read_text())
extras = json.loads((ROOT / "extras.json").read_text())

if len(sys.argv) > 2:
    old = json.loads(subprocess.check_output(["git", "-C", str(ROOT), "show", f"{sys.argv[2]}:rows.json"]))
    if rows[:len(old)] != old:
        bad("existing rows changed or reordered")

older = [r for r in rows if "tr" in r]
for r in older:
    who = f"{r['m']} {r['q']} {r['e']} {r['d']} ({r['src']})"
    text = line(r["src"])
    if round(r["s"] / 225 * 100, 1) != r["p"]:
        bad(f"{who}: percent {r['p']} != solved/225")
    if not re.search(rf"(?<![\d.]){re.escape(str(r['p']))}%", text):
        bad(f"{who}: {r['p']}% not on the source line")
    derived = "derived" in r.get("n", "")
    if not derived and not re.search(rf"(?<![\d.]){r['s']}(?![\d.])", text):
        bad(f"{who}: solved {r['s']} not on the source line")
    if r["t1"] is not None and not re.search(rf"(?<![\d.]){r['t1']}(?![\d.])", text):
        bad(f"{who}: first try {r['t1']} not on the source line")
    if r["tr"] == 10 and "10 tries" not in text:
        bad(f"{who}: 10-try row but the source line does not say 10 tries")
    if r["tr"] not in (2, 10):
        bad(f"{who}: unexpected tries {r['tr']}")
print(f"older-protocol rows: {len(older)} checked ({sum(r['tr'] == 2 for r in older)} two-try, {sum(r['tr'] == 10 for r in older)} ten-try)")

for t in extras["tts"]:
    cells = [c.strip() for c in line(t["src"]).strip("|").split("|")]
    mine = [t[k] for k in ("run", "b2", "fin", "med", "w5", "w10", "w30")]
    if cells != mine:
        bad(f"time-to-solution {t['src']}: {mine} != {cells}")
print(f"time-to-solution rows: {len(extras['tts'])} checked")

for e in extras["engines"]:
    cells = [c.strip() for c in line(e["src"]).strip("|").split("|")]
    name = re.match(r"\[(.+?)\]\((.+?)\)", cells[0])
    mine = {"name": e["name"], "url": e["url"], "what": e["what"], "models": e["models"], "strength": e["strength"], "limit": e["limit"]}
    theirs = {"name": name.group(1), "url": name.group(2), "what": cells[1], "models": cells[2], "strength": cells[3], "limit": cells[4]}
    for k in mine:
        if k not in e.get("ed", []) and mine[k] != theirs[k]:
            bad(f"engine {e['name']} {k} differs from {e['src']}")
print(f"engine rows: {len(extras['engines'])} checked; edited cells: " + ", ".join(f"{e['name']}.{k}" for e in extras["engines"] for k in e.get("ed", [])))

for item in extras["learned"]:
    for f, n, sub in item["chk"]:
        if sub not in line(f"{f}:{n}"):
            bad(f"learned point '{item['t'][:40]}': '{sub}' not at {f}:{n}")
print(f"engine-comparison statements: {len(extras['learned'])} checked")

if errors:
    print("\n".join("FAIL " + e for e in errors))
    sys.exit(1)
print("all source checks passed")
