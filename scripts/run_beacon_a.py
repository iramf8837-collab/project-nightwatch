"""
run_beacon_a.py
Scenario A (IR-2026-0147) — Simulated C2 endpoint
Listens on 127.0.0.1:8080 and logs every request.
This is a HARMLESS local HTTP server. No real C2.
"""

from http.server import BaseHTTPRequestHandler, HTTPServer
from datetime import datetime
import urllib.parse

PORT = 8080

class BeaconHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Parse the URL
        parsed = urllib.parse.urlparse(self.path)
        params = urllib.parse.parse_qs(parsed.query)
        d_value = params.get("d", [""])[0]

        # Log every request with timestamp
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{ts}] GET {self.path}")
        if d_value:
            print(f"         d parameter (base64): {d_value}")

        # Respond 200 OK
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"OK")

    def do_POST(self):
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)
        print(f"[{ts}] POST {self.path} ({length} bytes)")
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

    def log_message(self, format, *args):
        # Suppress default noisy logging — we have our own
        pass

if __name__ == "__main__":
    print(f"=== Scenario A C2 endpoint (simulated) ===")
    print(f"Listening on http://127.0.0.1:{PORT}")
    print(f"Press Ctrl+C to stop.\n")
    server = HTTPServer(("127.0.0.1", PORT), BeaconHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        