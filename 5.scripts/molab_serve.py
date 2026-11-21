"""Local file bridge for the molab workflow (see 1.docs/operations/marimo-gpu-workflow.md).

Serves a folder to the browser pane with CORS headers and accepts PUT uploads into <folder>/inbox.
    python 5.scripts/molab_serve.py outputs/transfer 8767
"""
import os
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.abspath(sys.argv[1])
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 8767


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, PUT, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Access-Control-Allow-Private-Network", "true")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(204)
        self.end_headers()

    def do_PUT(self):
        name = os.path.basename(self.path)  # basename only: no path traversal out of inbox
        if not name or name.startswith("."):
            self.send_error(400)
            return
        n = int(self.headers.get("Content-Length", 0))
        with open(os.path.join(ROOT, "inbox", name), "wb") as f:
            f.write(self.rfile.read(n))
        self.send_response(201)
        self.end_headers()


if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "inbox"), exist_ok=True)
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
