from http.server import BaseHTTPRequestHandler, HTTPServer
import json

# Synthetic records only. Never add real member data here.
MEMBERS = {
    "demo-001": {"member_id": "demo-001", "status": "ACTIVE", "plan": "SYNTHETIC-BASIC"},
    "demo-002": {"member_id": "demo-002", "status": "INACTIVE", "plan": "SYNTHETIC-PLUS"},
    "demo-003": {"member_id": "demo-003", "status": "ACTIVE", "plan": "SYNTHETIC-PLUS"},
}

INDEX_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Member Lookup (Synthetic Demo)</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 2rem; max-width: 40rem; }
    .error { color: #b00020; }
    .badge { padding: 2px 8px; border-radius: 4px; }
    .ACTIVE { background: #d4edda; }
    .INACTIVE { background: #f8d7da; }
  </style>
</head>
<body>
  <h1>Member Lookup</h1>
  <p>Synthetic demo data only.</p>
  <form id="lookup-form">
    <label for="member-id">Member ID</label>
    <input id="member-id" name="member-id" type="text" autocomplete="off">
    <button id="lookup-btn" type="submit">Look up</button>
  </form>
  <p id="message" role="alert" aria-live="polite"></p>
  <section id="result" hidden>
    <h2>Member details</h2>
    <p>ID: <span data-testid="member-id">-</span></p>
    <p>Status: <span data-testid="member-status" class="badge">-</span></p>
    <p>Plan: <span data-testid="member-plan">-</span></p>
  </section>
  <script>
    const form = document.getElementById("lookup-form");
    const input = document.getElementById("member-id");
    const message = document.getElementById("message");
    const result = document.getElementById("result");

    function showMessage(text, isError) {
      message.textContent = text;
      message.className = isError ? "error" : "";
    }

    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      result.hidden = true;
      const id = input.value.trim();
      if (!id) {
        showMessage("Please enter a member ID.", true);
        return;
      }
      showMessage("Searching...", false);
      try {
        const response = await fetch("/api/members/" + encodeURIComponent(id));
        if (response.status === 404) {
          showMessage("Member not found.", true);
          return;
        }
        if (!response.ok) {
          showMessage("Service unavailable. Please try again.", true);
          return;
        }
        const member = await response.json();
        document.querySelector("[data-testid=member-id]").textContent = member.member_id;
        const status = document.querySelector("[data-testid=member-status]");
        status.textContent = member.status;
        status.className = "badge " + member.status;
        document.querySelector("[data-testid=member-plan]").textContent = member.plan;
        result.hidden = false;
        showMessage("", false);
      } catch (err) {
        showMessage("Service unavailable. Please try again.", true);
      }
    });
  </script>
</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, payload):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_html(self, html):
        body = html.encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            return self._send_html(INDEX_HTML)
        if self.path == "/health":
            return self._send(200, {"status": "ok"})
        prefix = "/api/members/"
        if self.path.startswith(prefix):
            member = MEMBERS.get(self.path[len(prefix):])
            if member:
                return self._send(200, member)
        return self._send(404, {"error": "not_found"})

    def log_message(self, fmt, *args):
        # Keep demo logs free of request payloads.
        print("mock-app:", fmt % args)


if __name__ == "__main__":
    print("Synthetic demo app: http://127.0.0.1:8000")
    HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
