from dataclasses import dataclass


@dataclass
class SensorReading:
    sensor_id: str
    stress: float
    temperature: float
    vibration: float
    timestamp: float