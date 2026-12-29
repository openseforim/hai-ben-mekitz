"""Local preview at /hai-ben-mekitz/ with the site's shared files. The work is not on the site yet, so this server adds it to the
list of works in os.js in memory; no file of the site is changed.   py -3.13 scripts/serve_preview.py [port]"""
import functools
import http.server
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT.parent / "openseforim-site"
SLUG = "hai-ben-mekitz"


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?")[0] == "/assets/os.js":
            t = (SITE / "assets" / "os.js").read_text(encoding="utf-8")
            t = t.replace("/*TITLES*/{", '/*TITLES*/{"%s": "*Ḥai ben Mekitz*", ' % SLUG, 1).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/javascript; charset=utf-8")
            self.send_header("Content-Length", str(len(t)))
            self.end_headers()
            self.wfile.write(t)
            return
        super().do_GET()

    def translate_path(self, path):
        p = path.split("?", 1)[0].split("#", 1)[0]
        if p.startswith(f"/{SLUG}/"):
            return str(ROOT / "docs" / (p[len(SLUG) + 2:] or "index.html"))
        return super().translate_path(path)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


port = int(sys.argv[1]) if len(sys.argv) > 1 else 8784
http.server.ThreadingHTTPServer(("127.0.0.1", port), functools.partial(Handler, directory=str(SITE))).serve_forever()
