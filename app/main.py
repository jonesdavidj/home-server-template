from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

PORT = 8080


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path
        if path in {"/", "/api/health"}:
            self.send_json(200, b'{"status":"ok","service":"template"}')
        else:
            self.send_json(404, b'{"error":"Not found"}')

    def send_json(self, status, body):
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_request(self, code="-", size="-"):
        # Query strings may contain user data. Log only these fixed route labels.
        path = urlsplit(self.path).path
        endpoint = {"/": "root", "/api/health": "health"}.get(path, "other")
        self.log_message("endpoint=%s status=%s", endpoint, code)


if __name__ == "__main__":
    with ThreadingHTTPServer(("", PORT), Handler) as httpd:
        httpd.serve_forever()
