"""Local preview server for Pagewick that behaves like the production host.

Real files are served with 200. Any path that does not match a file gets 404.html
with HTTP status 404 (same as Netlify, Cloudflare Pages and GitHub Pages).

    python serve.py            # http://localhost:8404
    python serve.py 9000       # custom port
"""
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NOT_FOUND = ROOT / "404.html"


class TownHandler(SimpleHTTPRequestHandler):
    def send_error(self, code, message=None, explain=None):
        if code != 404:
            return super().send_error(code, message, explain)
        body = NOT_FOUND.read_bytes()
        self.send_response(404, "Not Found")
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)


def main() -> None:
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8404
    if not NOT_FOUND.is_file():
        raise SystemExit(f"404.html missing at {NOT_FOUND}")
    server = ThreadingHTTPServer(("127.0.0.1", port), partial(TownHandler, directory=str(ROOT)))
    print(f"Pagewick on http://localhost:{port}  (try http://localhost:{port}/deep/lost/page)")
    server.serve_forever()


if __name__ == "__main__":
    main()
