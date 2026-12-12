#!/usr/bin/env python3
"""Rebuild every generated part of README.md and index.html from the data files.

Usage: python3 tools/build_readme_table.py
Data: rows.json (every run; rows with a "tr" field are the older 2-try protocol)
      extras.json (time-to-solution table and engine comparison from the archived repo)
Only the text between marker comments is replaced, so running it twice gives no diff.
Rows are ordered like the page: model, quant, engine, date (numeric-aware,
case-insensitive), so each model's rows stay together and models run A to Z.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE = "https://github.com/AI-Development-Work/aimos-benchmark-results"
FLAGS = {  # same footnotes as the page
    "T": "thinking could not be turned off (lowest reasoning setting used)",
    "P": "hardware speed reduced during the run, times not comparable",
    "E": "most failures were malformed diff edits",
}
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def marks(name):
    return f"<!-- {name}-START -->", f"<!-- {name}-END -->"


def key(r):
    """Natural sort key, matching the page's Intl.Collator numeric ordering."""
    # the em dash (no quant / no engine) sorts first, as in the browser's collator
    nat = lambda s: [int(t) if t.isdigit() else t.lower().replace("—", " ") for t in re.split(r"(\d+)", s)]
    return (nat(r["m"]), nat(r["q"]), nat(r["e"]), r["d"])


def day(d):
    y, m, dd = d.split("-")
    return f"{int(dd)} {MONTHS[int(m) - 1]}"


def stats(rows):
    main = [r for r in rows if "tr" not in r]
    old = [r for r in rows if "tr" in r]
    ds = sorted(r["d"] for r in rows)
    return {
        "models": len({r["m"] for r in rows}), "runs": len(rows),
        "main": len(main), "main_models": len({r["m"] for r in main}),
        "old": len(old), "old_models": len({r["m"] for r in old}),
        "old2": sum(r["tr"] == 2 for r in old), "old10": sum(r["tr"] == 10 for r in old),
        "span": f"{day(ds[0])} to {day(ds[-1])} 2026",
    }


def headline(s):
    return (f"{s['models']} open models in {s['runs']} local runs: {s['main']} at up to 10 tries, "
            f"{s['old']} at 2 tries, plus an engine comparison")


def intro(s):
    return (f"Aider polyglot benchmark: all 225 exercises in six languages, diff edit format. The main table has "
            f"{s['main']} runs of {s['main_models']} models at up to 10 tries per exercise, thinking turned off where "
            f"the model allows it. A separate older-protocol section has {s['old']} runs of {s['old_models']} models "
            f"from the first campaign, {s['old2']} at 2 tries and {s['old10']} at 10 tries. Runs span {s['span']}, on local "
            f"workstation GPUs (NVIDIA RTX PRO 6000 Blackwell, 96 GB each), 1 to 4 cards. Single-model results only.")


def note(r):
    parts = [r["n"]] if r.get("n") else []
    if r.get("f") in FLAGS:
        parts.append(FLAGS[r["f"]])
    if r.get("o"):
        parts.append("older settings (Nov 2026, temperature 0)")
    return "; ".join(parts)


def gp(r):
    return "not recorded" if r["g"] is None else r["g"]


def main_table(rows):
    head = ("| Model | Quant | Engine | GPUs | Solved / 225 | % | First try | Mean tries "
            "| Median s | Mean s | Date | Note |\n|---|---|---|---|---|---|---|---|---|---|---|---|")
    lines = [head]
    for r in sorted(rows, key=key):
        lines.append(f"| {r['m']} | {r['q']} | {r['e']} | {gp(r)} | {r['s']} | {r['p']:g} | {r['t1']} "
                     f"| {r['mt']:g} | {r['md']:g} | {r['mn']:g} | {r['d']} | {note(r)} |")
    return "\n".join(lines)


def old_table(rows):
    head = ("| Model | Quant | Engine | GPUs | Tries | Thinking | Solved / 225 | % | First try | Date | Note | Source |\n"
            "|---|---|---|---|---|---|---|---|---|---|---|---|")
    lines = [head]
    for r in sorted(rows, key=key):
        t1 = "not recorded" if r["t1"] is None else r["t1"]
        file, ln = r["src"].split(":")
        src = f"[{r['src']}]({ARCHIVE}/blob/main/{file}#L{ln})"
        lines.append(f"| {r['m']} | {r['q']} | {r['e']} | {gp(r)} | {r['tr']} | {r['th']} | {r['s']} | {r['p']:g} "
                     f"| {t1} | {r['d']} | {r.get('n', '')} | {src} |")
    return "\n".join(lines)


def tts_table(x):
    lines = ["| Run | Benchmark (2 tries) | Solved (final) | Median time to solve | Within 5 min | Within 10 min | Within 30 min |",
             "|---|---|---|---|---|---|---|"]
    for t in x["tts"]:
        lines.append(f"| {t['run']} | {t['b2']} | {t['fin']} | {t['med']} | {t['w5']} | {t['w10']} | {t['w30']} |")
    return "\n".join(lines)


def eng_block(x):
    lines = ["| Engine | What it is | Models | Where it shines | Limits seen |", "|---|---|---|---|---|"]
    for e in x["engines"]:
        lines.append(f"| [{e['name']}]({e['url']}) | {e['what']} | {e['models']} | {e['strength']} | {e['limit']} |")
    lines += ["", "What the runs show:", ""] + [f"{i}. {l['t']}" for i, l in enumerate(x["learned"], 1)]
    return "\n".join(lines)


def replace(text, name, body, sep="\n"):
    a_m, b_m = marks(name)
    a, b = text.index(a_m) + len(a_m), text.index(b_m)
    return text[:a] + sep + body + sep + text[b:]


def main():
    rows = json.loads((ROOT / "rows.json").read_text())
    extras = json.loads((ROOT / "extras.json").read_text())
    s = stats(rows)
    old = [r for r in rows if "tr" in r]
    mainrows = [r for r in rows if "tr" not in r]

    readme = ROOT / "README.md"
    t = readme.read_text()
    t = replace(t, "INTRO", f"# Local LLM coding benchmark\n\n**{headline(s)}.** {intro(s)} The page groups runs by model (A to Z) and has a search box that covers every section.")
    t = replace(t, "RESULTS-TABLE", main_table(mainrows))
    t = replace(t, "OLD-TABLE", old_table(old))
    t = replace(t, "TTS-TABLE", tts_table(extras))
    t = replace(t, "ENGINES", eng_block(extras))
    readme.write_text(t)

    page = ROOT / "index.html"
    h = page.read_text()
    a, b = h.index("// DATA-START"), h.index("// DATA-END")
    data = f"// DATA-START\nconst ALL={json.dumps(rows)};\nconst X={json.dumps(extras)};\n"
    h = h[:a] + data + h[b:]
    page.write_text(h)


if __name__ == "__main__":
    main()
