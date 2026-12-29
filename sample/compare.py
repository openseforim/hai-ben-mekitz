"""Counts, for each place where the Berlin manuscript and Goldberg's text of 1845 differ, with which of the two the Vatican manuscript goes.
  py -3.13 -I compare.py        Full and short spelling (vav, yod) is not counted as a difference."""
import difflib, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
D = Path(__file__).parent
T = {n: (D / f"{n}.txt").read_text(encoding="utf-8").split() for n in ("berlin", "vatican", "goldberg-1845")}
key = lambda w: w[0] + re.sub("[וי]", "", w[1:-1]) + w[-1] if len(w) > 2 else w
def share(a, b):
    m = difflib.SequenceMatcher(None, [key(x) for x in T[a]], [key(x) for x in T[b]], autojunk=False)
    return sum(x.size for x in m.get_matching_blocks()), m
for a, b in (("vatican", "berlin"), ("vatican", "goldberg-1845"), ("berlin", "goldberg-1845")):
    n, _ = share(a, b); print(f"{a} ({len(T[a])} words) / {b} ({len(T[b])}): {n} words in common, {200*n/(len(T[a])+len(T[b])):.0f}%")
def at(a, b, i1, i2):
    """The words of b at the place i1:i2 of a, with one word on each side."""
    _, m = share(a, b); f = {}
    for x in m.get_matching_blocks():
        for k in range(x.size): f[x.a + k] = x.b + k
    lo = next((f[k] for k in range(i1 - 1, -1, -1) if k in f), -1); hi = next((f[k] for k in range(i2, len(T[a])) if k in f), len(T[b]))
    return T[b][lo + 1:hi]
_, m = share("berlin", "goldberg-1845"); c = {"Berlin": 0, "Goldberg": 0, "its own": 0}
for op, i1, i2, j1, j2 in m.get_opcodes():
    if op == "equal": continue
    v = at("berlin", "vatican", i1, i2); k = lambda x: [key(w) for w in x]
    who = "Berlin" if k(v) == k(T["berlin"][i1:i2]) else "Goldberg" if k(v) == k(T["goldberg-1845"][j1:j2]) else "its own"
    c[who] += 1
    print(" | ".join((" ".join(T["berlin"][i1:i2]) or "-", " ".join(v) or "-", " ".join(T["goldberg-1845"][j1:j2]) or "-", who)))
print(c)
