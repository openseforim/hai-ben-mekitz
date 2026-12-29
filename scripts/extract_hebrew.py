"""From data/part-NN.rows.txt (a Hebrew row, its English row, an empty line) to the files of the kit's builder: data/he_all.json, data/part-NN.en.txt,
data/ed_notes.he.json and ed_notes.en.json (the readings of the Vatican manuscript, from data/vatican-NN.json).
  py -3.13 -I scripts/extract_hebrew.py
@heading (the Arabic heading of the manuscript) or @prose starts a block; <p140> stands before the first word of page 140 of the print of 1886; " / " divides the
rhymed clauses, which the manuscript divides by two small strokes, or not at all."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
blocks = []
notes = {}
for f in sorted((ROOT / "data").glob("vatican-*.json")):
    notes.update(json.loads(f.read_text(encoding="utf-8")))
for f in sorted((ROOT / "data").glob("part-*.rows.txt")):
    num, en, cur = int(f.name[5:7]), [], None
    for chunk in re.split(r"\n\s*\n", f.read_text(encoding="utf-8").strip()):
        t = chunk.split("\n")
        if t[0].startswith("@"):
            cur = {"kind": "verse", "act": 1, "scene": num, "heading": t.pop(0) == "@heading", "lines": [], "calls": [], "pages": []}
            blocks.append(cur)
            en.append([])
        if len(t) != 2:
            sys.exit(f"{f.name}: a row must have one Hebrew and one English line: {t}")
        he, eng = t
        cur["pages"] += [[len(cur["lines"]), int(p)] for p in re.findall(r"<p(\d+)>", he)]
        cur["calls"] += [[len(cur["lines"]), int(c)] for c in re.findall(r"\{(\d+)\}", eng)]
        cur["lines"].append(" ".join(re.sub(r"<p\d+>", " ", he).split()))
        en[-1].append(eng.strip())
    (ROOT / "data" / f"part-{num:02d}.en.txt").write_text("\n\n".join("\n".join(b) for b in en) + "\n", encoding="utf-8", newline="\n")
used = {c for b in blocks for _, c in b["calls"]}
if used != {int(k) for k in notes}:
    sys.exit(f"calls and data/vatican-NN.json differ: {used ^ {int(k) for k in notes}}")


for f in [*(ROOT / "data").glob("part-*.rows.txt"), *(ROOT / "data").glob("part-*.notes.json"), *(ROOT / "data").glob("vatican-*.json")]:
    if "\u0307" in f.read_text(encoding="utf-8"):
        print(f"WARNING {f.name}: a combining dot (U+0307): the Hebrew fonts of the site do not have it, and phones show boxes; write a geresh after the letter")
live = [b for b in blocks if b["scene"] in C.PARTS]        # every part is checked; only the parts in config.PARTS are written for the build
notes = {k: v for k, v in notes.items() if int(k) // 1000 in C.PARTS}


def dump(name, d):
    (ROOT / "data" / name).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


dump("he_all.json", live)
dump("ed_notes.he.json", {k: v[0] for k, v in notes.items()})
dump("ed_notes.en.json", {k: v[1].replace("*", "") for k, v in notes.items()})
print(len(blocks), "blocks,", sum(len(b["lines"]) for b in blocks), "rows,", sum(len(x.replace("/", " ").split()) for b in blocks for x in b["lines"]), "Hebrew words,", len(notes), "readings")
