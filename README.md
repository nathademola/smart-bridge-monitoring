#  Smart Bridge Real-Time Monitoring Engine

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Architecture](https://img.shields.io/badge/Design-Scalable-green)
![Status](https://img.shields.io/badge/Phase-Foundations-orange)

A production-style structural health monitoring core built in pure Python.

This project simulates high-frequency sensor ingestion for large-scale civil infrastructure (bridges, towers, dams) and demonstrates scalable in-memory analytics design.

---

##  Overview

The system processes continuous sensor streams while maintaining:

- ✅ Real-time danger detection
- ✅ Rolling historical windows
- ✅ Top-K stress spike tracking
- ✅ Architecture readiness for distributed ingestion
- ✅ AI anomaly detection compatibility

This project focuses on engineering discipline, not tutorial scripting.

---

## Problem Context

Modern bridges deploy thousands of structural sensors measuring:

- Stress
- Temperature
- Vibration
- Timestamped telemetry

A monitoring core must:

- Detect anomalies instantly
- Maintain recent history efficiently
- Scale ingestion safely
- Avoid unnecessary computation
- Remain future-proof for AI integration

---

## Architecture Design

### High-Level System Flow


Sensors   
↓    
(Message Queue – future integration)  
↓   
Processing Engine   
↓   
In-Memory Analytics Layer   
↓   
Persistent Storage Layer (future integration)   
↓   
AI Anomaly Service (future extension)


The current implementation focuses on the **processing core**.

---

## Core Engineering Decisions

### 1️⃣ O(1) Sensor Lookup

```python
dict[sensor_id]
```

- Maintains latest state per sensor
- Constant-time access
- Scales efficiently with large sensor counts

### 2️⃣ Rolling Window History
```python
from collections import deque
deque(maxlen=500)
```

-  Fixed memory footprint
- Automatic eviction of old readings
- O(1) append operations

Prevents memory growth under high-frequency ingestion.

### 3️⃣ Top-K Streaming Spike Detection

```python
import heapq
heapq.heappush()
heapq.heappop()
``` 

- Maintains highest stress readings
- O(log k) complexity
- Avoids repeated full sorting

Optimal for continuous streaming environments.

### 4️⃣ On-Demand Sorting

```python
sorted(history, key=lambda r: r.timestamp)
```

Full sorting is performed **only when required for reporting,** avoiding unnecessary CPU overhead.

---

## 📂 Project Structure

```
smart-bridge-monitoring/
│
├── monitoring/
│   ├── models.py
│   ├── engine.py
│   └── logger.py
│
├── cli.py
├── benchmark.py
├── test_engine.py
└── README.md
```


---

## ⚙️ Features

- Modular class-based design
- Real-time alert classification
- Performance benchmarking script
- CLI simulation interface
- Unit test coverage
- Zero external dependencies


---

## Installation

### Clone the repository:

```bash
git clone https://github.com/yourusername/smart-bridge-monitoring.git
cd smart-bridge-monitoring
```

No external dependencies required.

### Running the CLI Simulation

```bash
python cli.py --simulate 1000
```

Simulates real-time sensor ingestion and prints alerts + top stress readings.

### Running Performance Benchmark

```bash
python benchmark.py
```
### Example output:

```
Processed 100000 readings
Time taken: 0.82 seconds
Throughput: 121951 readings/sec
```

(Machine dependent)


###  Running Unit Tests

```bash
python -m unittest test_engine.py
```

Tests validate:
- Correct Top-K enforcement
- Alert triggering logic
- Proper sensor state updates


---

## Scalability Considerations

Designed to integrate with:
- Distributed message queues
- Time-series databases
- AI anomaly detection services
- Cloud deployment environments

The processing engine is intentionally decoupled for horizontal scaling. 

---

## Future Extensions

- Kafka-style streaming ingestion
- Time-series database persistence
- REST API layer (FastAPI)
- Docker containerization
- Cloud deployment (AWS / GCP / Azure)
- ML-based anomaly detection module



---

## Why This Project Matters

This project represents:

**Civil Engineering × Software Systems × AI Readiness**

It demonstrates:
- Correct data structure selection
- Time complexity awareness
- Architecture-first thinking
- Scalable system design principles

Built as part of a disciplined engineering roadmap.


---

## Author

**Ademola Jonathan Ogunrinde**  
Civil Engineering | Backend Systems | AI Engineering  
Building infrastructure-grade systems with long-term discipline.


---

## License

This project is licensed under the MIT License — see the LICENSE file for details.