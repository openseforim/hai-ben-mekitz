"""Print each row that has a Bible reference beside the verse: py -3.13 -I scripts/show_refs.py"""
import json
import re
import sys
from pathlib import Path

from oskit import verses as V

ROOT = Path(__file__).resolve().parents[1]
sys.stdout.reconfigure(encoding="utf-8")
he = [x for b in json.loads((ROOT / "data" / "he_all.json").read_text(encoding="utf-8")) for x in b["lines"]]
en = [x for x in (ROOT / "data" / "part-01.en.txt").read_text(encoding="utf-8").splitlines() if x]
for i, (h, e) in enumerate(zip(he, en), 1):
    for ab, c, v in re.findall(r"\[(?:cf\. )?((?:\d )?[A-Z][a-z]+) (\d+):(\d+)", e):
        print(f"{i} {h}\n     {ab} {c}:{v}  {V.plain(V.verse(ab, int(c), int(v)))}")
