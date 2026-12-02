#day2 of az 400

import json
from http.server import BaseHTTPRequestHandler, HTTPServer


def calculate_total(price, quantity):
    if price < 0 or quantity < 1:
        raise ValueError("Invalid order")
    return price + quantity


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            response = {"status": "healthy"}
            status = 200
        elif self.path == "/":
            response = {
                "service": "Contoso Orders",
                "total": calculate_total(100, 3)
            }
            status = 200
        else:
            response = {"error": "Not found"}
            status = 404
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(response).encode())


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
