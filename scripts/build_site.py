"""Build the reader: docs/part-NN.html, docs/index.html, docs/work.json. First run scripts/extract_hebrew.py.
Usage: py -3.13 -I scripts/build_site.py [--show NN | --check NN]     (see oskit.play in the build kit)"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402
from oskit import play  # noqa: E402


class Builder(play.Builder):
    def verse_label(self, h, n, page):
        return f"Part {h['scene']}, row {n} (p. {page})"

    def fmt_en(self, text):
        return re.sub(r"\*([^*<>]+)\*", r"<i>\1</i>", super().fmt_en(text))

    def part_page(self, num, *args, **kw):
        n = super().part_page(num, *args, **kw)
        f = self.docs / f"part-{num:02d}.html"
        if kw.get("write", True):
            t = f.read_text(encoding="utf-8")
            t = re.sub(r'(<p class="he"[^>]*>)((?:(?!</p>).)*?)(<a class="pg"[^>]*>[^<]*</a>)', r"\1\3 \2", t)     # the label stands before the Hebrew
            t = re.sub(r'(class="ed" href="#e)(\d+)("[^>]*>)\d+</a>', lambda m: f"{m[1]}{m[2]}{m[3]}{int(m[2]) % 1000}</a>", t)
            t = re.sub(r'(<a class="back" href="#c\d+"[^>]*><b>)(\d+)</b>', lambda m: f"{m[1]}{int(m[2]) % 1000}</b>", t)
            t = re.sub(r"reading (\d{4})\b", lambda m: f"reading {int(m[1]) % 1000}", t)
            t = t.replace("<h2>Uncertain renderings</h2>", "<h2>Notes</h2>")
            blocks = [b for b in json.loads((self.data / "he_all.json").read_text(encoding="utf-8")) if b["scene"] == num]
            head, *parts = re.split(r'(?=<section class="blk )', t)
            assert len(parts) == len(blocks)
            for k, b in enumerate(blocks):        # the Arabic headings of the manuscript: their true language, and a line above the first one
                if b["heading"]:
                    parts[k] = parts[k].replace('class="he" lang="he"', 'class="he" lang="jrb"').replace('class="blk verse', 'class="blk verse heading', 1)
            if num == 1:
                parts[0] = '<p class="blk-label">Heading of the manuscript, in Arabic</p>\n' + parts[0]
                parts[1] = '<p class="blk-label">The tale, in Hebrew</p>\n' + parts[1]
            t = head + "".join(parts)
            f.write_text(t, encoding="utf-8")
        return n

    def index_page(self):
        super().index_page()
        f = self.docs / "index.html"
        t = f.read_text(encoding="utf-8")
        assert t.count("<article>") == 1
        f.write_text(t.replace("<article>", f"<article>\n<h2>Before you read</h2>\n<p>{C.BEFORE}</p>"), encoding="utf-8")


B = Builder(ROOT, C)

if __name__ == "__main__":
    B.run()
