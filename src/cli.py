
from __future__ import annotations

import json

from .engine import detect_anomalies
from .models import MetricPoint


def main() -> None:
    points = [
        MetricPoint("2026-04-01T00:00:00", 10),
        MetricPoint("2026-04-01T01:00:00", 11),
        MetricPoint("2026-04-01T02:00:00", 9),
        MetricPoint("2026-04-01T03:00:00", 35),
    ]
    print(json.dumps([point.__dict__ for point in detect_anomalies(points)], indent=2))


if __name__ == "__main__":
    main()
