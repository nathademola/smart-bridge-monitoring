import argparse
import random
import time

from monitoring.engine import MonitoringEngine
from monitoring.models import SensorReading
from monitoring.logger import configure_logger


def simulate(engine: MonitoringEngine, iterations: int):
    logger = configure_logger()

    for i in range(iterations):
        reading = SensorReading(
            sensor_id=f"S{i % 50}",
            stress=random.uniform(10, 100),
            temperature=random.uniform(20, 40),
            vibration=random.uniform(0.1, 5.0),
            timestamp=time.time()
        )

        alert = engine.add_reading(reading)
        if alert:
            logger.warning(alert)

    logger.info("Simulation complete.")
    logger.info("Top stress readings:")
    for spike in engine.get_top_spikes():
        logger.info(spike)


def main():
    parser = argparse.ArgumentParser(
        description="Smart Bridge Monitoring CLI"
    )

    parser.add_argument(
        "--simulate",
        type=int,
        help="Number of simulated readings"
    )

    args = parser.parse_args()

    engine = MonitoringEngine()

    if args.simulate:
        simulate(engine, args.simulate)


if __name__ == "__main__":
    main()