from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class Handler(BaseHTTPRequestHandler):
    def _send(self, status, payload):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            return self._send(200, {"status": "ok"})
        if self.path == "/api/members/demo-001":
            return self._send(200, {
                "member_id": "demo-001",
                "status": "ACTIVE",
                "plan": "SYNTHETIC-BASIC"
            })
        return self._send(404, {"error": "not_found"})

    def log_message(self, fmt, *args):
        # Keep demo logs free of request payloads.
        print("mock-app:", fmt % args)

if __name__ == "__main__":
    print("Synthetic demo API: http://127.0.0.1:8000")
    HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
