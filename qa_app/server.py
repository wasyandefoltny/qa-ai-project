"""Small local API: valid integer quantity 1–10; unknown routes return 404."""
import json
from http.server import BaseHTTPRequestHandler


class OrderHandler(BaseHTTPRequestHandler):
    def send_json(self, status, data):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != "/orders":
            self.send_json(404, {"error": "not_found"})
            return
        try:
            data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
        except (ValueError, UnicodeError):
            self.send_json(400, {"error": "invalid_json"})
            return
        quantity = data.get("quantity") if isinstance(data, dict) else None
        if type(quantity) is not int or not 1 <= quantity <= 10:
            self.send_json(400, {"error": "invalid_quantity"})
            return
        self.send_json(201, {"quantity": quantity, "total": quantity * 5})

    def log_message(self, *_args):
        pass
