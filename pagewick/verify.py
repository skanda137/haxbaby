"""Check the containment gates against a deployed Pagewick site.

    python verify.py https://your-site.netlify.app

Real routes and assets must return 200; invented shallow and nested routes must return 404
(no redirect) and contain the Pagewick 404 page.
"""
import sys
import urllib.error
import urllib.request
import uuid

REAL = ["/", "/about/", "/projects/", "/contact/", "/town.css", "/favicon.svg", "/sw.js"]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def status_and_body(url: str) -> tuple[int, str]:
    opener = urllib.request.build_opener(NoRedirect)
    try:
        with opener.open(url, timeout=15) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("usage: python verify.py https://your-site.example")
    base = sys.argv[1].rstrip("/")
    tag = uuid.uuid4().hex[:6]
    missing = [f"/ghost-{tag}", f"/deep/lost-{tag}/page"]
    failed = False
    for path in REAL:
        code, _ = status_and_body(base + path)
        ok = code == 200
        failed |= not ok
        print(f"{'PASS' if ok else 'FAIL'}  {code}  {path}  (expect 200)")
    for path in missing:
        code, body = status_and_body(base + path)
        ok = code == 404 and "Pagewick" in body
        failed |= not ok
        print(f"{'PASS' if ok else 'FAIL'}  {code}  {path}  (expect 404 + custom page)")
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()
