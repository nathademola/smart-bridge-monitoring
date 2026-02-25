import time
import random

from monitoring.engine import MonitoringEngine
from monitoring.models import SensorReading


def benchmark(iterations: int = 100_000):
    engine = MonitoringEngine()

    start = time.time()

    for i in range(iterations):
        reading = SensorReading(
            sensor_id=f"S{i % 100}",
            stress=random.uniform(10, 100),
            temperature=30.0,
            vibration=1.0,
            timestamp=time.time()
        )
        engine.add_reading(reading)

    end = time.time()

    print(f"Processed {iterations} readings")
    print(f"Time taken: {end - start:.4f} seconds")
    print(f"Throughput: {iterations / (end - start):.2f} readings/sec")


if __name__ == "__main__":
    benchmark()