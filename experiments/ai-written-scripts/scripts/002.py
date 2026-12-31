# packages: requests
# task: fetch JSON with a session and retries
import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        data = json.dumps({"path": self.path, "ok": True}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


server = HTTPServer(("127.0.0.1", 0), Handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}"

retry = Retry(total=3, backoff_factor=0.5, status_forcelist=[500, 502, 503], allowed_methods=["GET"])
with requests.Session() as session:
    session.mount("http://", HTTPAdapter(max_retries=retry))
    session.headers.update({"User-Agent": "demo/1.0"})
    resp = session.get(f"{base}/items", params={"page": 2}, timeout=5)
    resp.raise_for_status()
    print(resp.status_code, resp.json())

server.shutdown()
