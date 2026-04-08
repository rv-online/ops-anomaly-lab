
from __future__ import annotations

from statistics import mean, pstdev
from .models import MetricPoint


def detect_anomalies(points: list[MetricPoint], window: int = 3, threshold: float = 2.0) -> list[MetricPoint]:
    anomalies: list[MetricPoint] = []
    if len(points) <= window:
        return anomalies
    for index in range(window, len(points)):
        baseline = points[index - window:index]
        avg = mean(point.value for point in baseline)
        deviation = pstdev(point.value for point in baseline) or 1.0
        current = points[index]
        if abs(current.value - avg) / deviation >= threshold:
            anomalies.append(current)
    return anomalies
