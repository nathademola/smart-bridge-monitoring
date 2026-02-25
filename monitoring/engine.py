from collections import deque
import heapq
from typing import Dict, List, Optional
from .models import SensorReading


class MonitoringEngine:
    def __init__(self, history_limit: int = 500, top_k: int = 10):
        self.history_limit = history_limit
        self.top_k = top_k

        self.latest_readings: Dict[str, SensorReading] = {}
        self.history = deque(maxlen=self.history_limit)
        self.top_spikes = []

    def add_reading(self, reading: SensorReading) -> Optional[str]:
        self.latest_readings[reading.sensor_id] = reading
        self.history.append(reading)
        self._update_top_spikes(reading)
        return self._check_alert(reading)

    def _update_top_spikes(self, reading: SensorReading):
        heapq.heappush(self.top_spikes, (reading.stress, reading))
        if len(self.top_spikes) > self.top_k:
            heapq.heappop(self.top_spikes)

    def _check_alert(self, reading: SensorReading) -> Optional[str]:
        if reading.stress > 80:
            return f"CRITICAL stress at {reading.sensor_id}"
        elif reading.stress > 60:
            return f"WARNING stress at {reading.sensor_id}"
        return None

    def get_top_spikes(self) -> List[SensorReading]:
        return sorted(
            [item[1] for item in self.top_spikes],
            key=lambda r: r.stress,
            reverse=True
        )

    def get_sorted_history(self) -> List[SensorReading]:
        return sorted(self.history, key=lambda r: r.timestamp)

    def get_latest_sensor(self, sensor_id: str) -> Optional[SensorReading]:
        return self.latest_readings.get(sensor_id)