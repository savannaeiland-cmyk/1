#!/usr/bin/env python3
from http.server import HTTPServer, SimpleHTTPRequestHandler
import json
import random
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

WEAPONS = {
    "M4A1": 32500,
    "AKM": 29800,
    "Vector": 41200,
    "M24": 46800,
    "MP7": 38900,
    "PKM": 35500,
    "S12K": 27600,
    "SCAR-H": 44200,
}

LAST = WEAPONS.copy()


def next_prices():
    data = []
    for name, last_price in LAST.items():
        drift = random.uniform(-0.025, 0.025)
        price = max(1200, int(last_price * (1 + drift)))
        LAST[name] = price
        direction = "up" if price > last_price else "down" if price < last_price else "same"
        data.append(
            {
                "name": name,
                "price": price,
                "change": price - last_price,
                "changePercent": round((price - last_price) / last_price * 100, 2),
                "direction": direction,
            }
        )

    data.sort(key=lambda x: x["price"], reverse=True)
    return {
        "updatedAt": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "items": data,
    }


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(STATIC_DIR), **kwargs)

    def do_GET(self):
        if self.path == "/api/prices":
            payload = next_prices()
            raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(raw)
            return

        if self.path in ("/", "/index.html"):
            self.path = "/index.html"

        return super().do_GET()


if __name__ == "__main__":
    host = "0.0.0.0"
    port = 8000
    print(f"Delta Ops weapon price server running at http://{host}:{port}")
    HTTPServer((host, port), Handler).serve_forever()
