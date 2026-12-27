# wrench_server.py
# "Wrench Before Wreck": serves one web page plus the fleet data it shows.
# All numbers come from the real code: km_wachter (the 80% rule) and analyze (the risk score).
#
# Run:  python wrench_server.py      then open  http://localhost:8000

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from analyze import load_scored
from km_wachter import SERVICE_INTERVAL_KM, needs_service, wear_percent

WATCH_RISK = 70          # cars below the 80% line but at or above this risk go on the watch list
PORT = 8000
PAGE = Path(__file__).with_name("index.html")


def build_payload() -> dict:
    """Score every car with the real rule and the risk score, plus headline numbers."""
    df = load_scored()
    cars = []
    for r in df.itertuples():
        car = {"id": r.car_id, "odometer": r.km_since_service, "last_service_km": 0}
        rule = needs_service(car)
        cars.append({
            "id": r.car_id,
            "km_since_service": int(r.km_since_service),
            "wear": round(wear_percent(r.km_since_service, SERVICE_INTERVAL_KM), 1),
            "avg_daily_km": int(r.avg_daily_km),
            "load_factor": float(r.load_factor),
            "risk": float(r.risk),
            "rule_flagged": rule,
            "watch": (not rule) and r.risk >= WATCH_RISK,
            "broke_down": bool(r.broke_down),
        })
    cars.sort(key=lambda c: c["risk"], reverse=True)

    flagged = [c for c in cars if c["rule_flagged"]]          # already sorted by risk
    watch = [c for c in cars if c["watch"]]
    top10, bottom10 = flagged[:10], flagged[-10:]
    summary = {
        "cars": len(cars),
        "broke_total": sum(c["broke_down"] for c in cars),
        "rule_flagged": len(flagged),
        "rule_caught": sum(c["broke_down"] for c in flagged),
        "top10_broke": sum(c["broke_down"] for c in top10),
        "bottom10_broke": sum(c["broke_down"] for c in bottom10),
        "watch": len(watch),
        "watch_caught": sum(c["broke_down"] for c in watch),
        "watch_risk": WATCH_RISK,
    }
    return {"summary": summary, "cars": cars}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path == "/api/fleet":
            body, kind = json.dumps(build_payload()).encode(), "application/json"
        elif self.path in ("/", "/index.html") and PAGE.exists():
            body, kind = PAGE.read_bytes(), "text/html; charset=utf-8"
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print(f"Wrench Before Wreck running at http://localhost:{PORT}  (Ctrl+C to stop)")
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
