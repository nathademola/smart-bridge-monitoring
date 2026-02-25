import unittest
import time

from monitoring.engine import MonitoringEngine
from monitoring.models import SensorReading


class TestMonitoringEngine(unittest.TestCase):

    def setUp(self):
        self.engine = MonitoringEngine(top_k=3)

    def test_add_reading(self):
        reading = SensorReading("S1", 50, 30, 1.2, time.time())
        self.engine.add_reading(reading)
        self.assertEqual(
            self.engine.get_latest_sensor("S1").stress,
            50
        )

    def test_top_k_limit(self):
        for i in range(5):
            reading = SensorReading(
                f"S{i}", 10 + i * 10, 30, 1.0, time.time()
            )
            self.engine.add_reading(reading)

        self.assertEqual(len(self.engine.get_top_spikes()), 3)

    def test_alert_trigger(self):
        reading = SensorReading("S1", 85, 30, 1.0, time.time())
        alert = self.engine.add_reading(reading)
        self.assertIsNotNone(alert)


if __name__ == "__main__":
    unittest.main()