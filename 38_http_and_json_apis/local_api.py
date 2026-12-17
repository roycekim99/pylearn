"""A tiny HTTP server on 127.0.0.1 for the lessons in this chapter."""
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

SONGS = ["intro", "drift", "static", "harbor", "outro"]


class Handler(BaseHTTPRequestHandler):
    hits: dict[str, int] = {}

    def log_message(self, *args):          # keep the lesson output clean
        pass

    def reply(self, status, body, headers=()):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        for name, value in headers:
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlsplit(self.path)
        query = parse_qs(url.query)
        if url.path == "/health":
            self.reply(200, {"ok": True})
        elif url.path == "/songs":
            start = int(query.get("cursor", ["0"])[0])
            more = start + 2 if start + 2 < len(SONGS) else None
            self.reply(200, {"items": SONGS[start:start + 2], "next_cursor": more})
        elif url.path == "/flaky":         # fails twice for each key, then works
            key = query.get("key", ["x"])[0]
            self.hits[key] = self.hits.get(key, 0) + 1
            if self.hits[key] <= 2:
                self.reply(503, {"error": "busy"}, [("Retry-After", "0")])
            else:
                self.reply(200, {"attempt": self.hits[key]})
        else:
            self.reply(404, {"error": "not found"})

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        try:
            payload = json.loads(self.rfile.read(length))
        except ValueError:
            self.reply(400, {"error": "body is not JSON"})
            return
        if "title" not in payload:
            self.reply(422, {"error": "title is required"})
        else:
            self.reply(201, {"id": 7, **payload})


def start() -> tuple[ThreadingHTTPServer, str]:
    """Start the server in a background thread. Returns (server, base_url)."""
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)   # port 0: any free port
    threading.Thread(target=server.serve_forever, args=(0.01,), daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_address[1]}"
