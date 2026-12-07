import os
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from jobfeed.feed import load, search

DATA_FILE = Path(__file__).resolve().parent / "data" / "jobs.json"


class JobAPI(BaseHTTPRequestHandler):
    def do_GET(self):
        request = urlsplit(self.path)
        if request.path != "/jobs":
            self.send_json(404, {"error": "Not found"})
            return

        query = parse_qs(request.query)
        results = search(
            load(DATA_FILE),
            city=query.get("city", [None])[0],
            role_contains=query.get("q", [None])[0],
        )
        self.send_json(200, results)

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    cloud_port = os.environ.get("PORT")
    host = "0.0.0.0" if cloud_port else "127.0.0.1"
    port = int(cloud_port) if cloud_port else 8000
    print(f"Job API listening on {host}:{port}", flush=True)
    HTTPServer((host, port), JobAPI).serve_forever()