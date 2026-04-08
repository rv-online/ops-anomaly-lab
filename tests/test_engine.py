
import unittest

from src.engine import detect_anomalies
from src.models import MetricPoint


class AnomalyTests(unittest.TestCase):
    def test_detects_spike(self) -> None:
        anomalies = detect_anomalies(
            [
                MetricPoint("t1", 10),
                MetricPoint("t2", 11),
                MetricPoint("t3", 9),
                MetricPoint("t4", 31),
            ]
        )
        self.assertEqual([point.ts for point in anomalies], ["t4"])

    def test_no_anomaly_for_stable_series(self) -> None:
        anomalies = detect_anomalies(
            [
                MetricPoint("t1", 10),
                MetricPoint("t2", 11),
                MetricPoint("t3", 9),
                MetricPoint("t4", 10),
            ]
        )
        self.assertEqual(anomalies, [])


if __name__ == "__main__":
    unittest.main()
