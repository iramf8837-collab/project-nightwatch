"""
run_backup_b.py
Scenario B (IR-2026-0148) — Simulated backup endpoint
Listens on 127.0.0.1:8443 and logs every request.
"""

from http.server import BaseHTTPRequestHandler, HTTPServer
from datetime import datetime
import json

PORT = 8443

class BackupHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)
        try:
            data = json.loads(body)
            print(f"[{ts}] POST {self.path}")
            print(f"         backup_id: {data.get('backup_id')}")
            print(f"         host: {data.get('host')}")
            print(f"         size: {data.get('size')} bytes")
            print(f"         status: {data.get('status')}")
        except Exception:
            print(f"[{ts}] POST {self.path} ({length} bytes, non-JSON)")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"status":"received"}')

    def do_GET(self):
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{ts}] GET {self.path}")
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'{"status":"ok"}')

    def log_message(self, format, *args):
        pass

if __name__ == "__main__":
    print("=== Scenario B backup endpoint (simulated) ===")
    print(f"Listening on http://127.0.0.1:{PORT}")
    print("Press Ctrl+C to stop.\n")
    server = HTTPServer(("127.0.0.1", PORT), BackupHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        
        