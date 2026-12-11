"""Serve two pages with a measurable configuration difference on loopback."""

import argparse
from http.server import BaseHTTPRequestHandler, HTTPServer

BASE = {"Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store"}
HARDENED = {
    "Content-Security-Policy": "default-src 'none'; frame-ancestors 'none'",
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "no-referrer",
}


def response(path):
    if path not in {"/baseline", "/hardened"}:
        return 404, BASE.copy(), b"<!doctype html><title>Missing</title><p>Page unavailable.</p>"
    headers = dict(BASE, **HARDENED) if path == "/hardened" else BASE.copy()
    body = b"<!doctype html><title>Local review</title><h1>Synthetic inventory view</h1>"
    return 200, headers, body


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, headers, body = response(self.path)
        self.send_response(status)
        for key, value in headers.items():
            self.send_header(key, value)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8766)
    args = parser.parse_args()
    with HTTPServer(("127.0.0.1", args.port), Handler) as server:
        print(f"Serving the lab on 127.0.0.1:{server.server_port}", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()
