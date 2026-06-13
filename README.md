# Smart Waste Management & Bin Level Detection System (IoT v2)

## 📌 Project Overview
This project is an industry-aligned Internet of Things (IoT) solution engineered to optimize municipal waste collection workflows. By replacing static, fixed-interval trash collection routes with real-time, dynamic sensor data, this system reduces operational costs, vehicle fuel usage, and container overflow incidents in modern smart cities.

The system calculates spatial clearance parameters, translates raw values into exact container volumetric fill percentages, processes edge-level threshold flags, logs analytical history locally, and streams live metrics to a secure cloud-native dashboard.

---

## ⚠️ Problem Statement
Traditional waste management systems rely on scheduled collection routes. Vehicles service containers regardless of whether they are entirely empty or critically overflowing. This operational approach causes:
*   **High Operational Inefficiencies:** Fleet trucks burn fuel and waste labor hours visiting empty bins.
*   **Environmental & Health Hazards:** Overfilled public trash bins lead to littering, odors, and pest issues.
*   **No Data Visibility:** Municipal authorities have zero real-time insights into city-wide waste production rates.

---

## ⚙️ Core Architecture & Operational Workflow

```text
[Ultrasonic Ping] ──> [ESP32 / Virtual Engine] ──> [Volumetric Conversion Math]
  │
  ├─► [Local CSV Data Logging] ──► 📁 data/bin_metrics_log.csv
  │
  ├─► [Cloud Telemetry Sync]   ──► 🌐 ThingSpeak API Endpoint Channel
  │
  └─► [State Actions]          ──► 🚨 0=EMPTY | 1=HALF | 2=FULL
```

### Analytical Data Pipeline:
1. **Input Signal:** An HC-SR04 ultrasonic sensor measures container clearance depth.
2. **Processing Core:** Distance variables calculate total fill percentage relative to internal container parameters.
3. **Local Architecture:** Logs continuous runtime entries inside `data/bin_metrics_log.csv`.
4. **Cloud Telemetry:** Publishes variables to a remote cloud channel via REST API payloads.
5. **Report Compilation:** Compiles professional PDF metrics inside the `outputs/` folder.

---

## 🛠️ Tech Stack & Components
*   **Hardware Framework (Production Specification):** ESP32 MCU, HC-SR04 Ultrasonic Sensor, Active Buzzer, Current-Limiting Resistor LEDs.
*   **Simulation & Analytics Engine (Validation Framework):** Python 3.10+, Requests Network Layer, FPDF Report Engine.
*   **Cloud Infrastructure:** ThingSpeak IoT Telemetry Platform.

---

## 🎨 Visual Evidence & Project Proofs

### 🔌 Edge Node Hardware Circuit Diagram
Below is the optimized, multi-component physical circuit schematic designed for edge data collection.
![Circuit Schematic](./circuit_diagram/circuit_simulation.png)

### 🚨 Real-Time Local State Machine Execution (Wokwi Outputs)
Visual validation of the hardware display layer reflecting immediate sensor thresholds across state boundaries:
*   **Empty State (0-40% Capacity):** Baseline monitoring operational window.
    ![Empty State](./images/state_empty.png)
*   **Half-Full State (40-80% Capacity):** Fill levels accumulating safely.
    ![Half-Full State](./images/state_half_full.png)
*   **Full Critical Alert State (>80% Capacity):** Triggers visual LED glow and continuous audio buzzer dispatch alerts.
    ![Full State Alert](./images/state_full_alert.png)

### 🖥️ Core Local Simulation Analytics Trace
The backend console validating our mathematical scaling formulas during incremental filling simulation cycles.
![Terminal Log](./images/terminal_output.png)

### 📊 Local Storage Architecture Logs (Plain Text Analytics Data Layer)
Spreadsheet logging confirmation tracing operational metrics securely to local data directories.
![CSV File Database](./images/csv_data_log.png)

### 📄 Executive Analytical Compliance Report PDF Compilation
Formally structured executive PDF print summary output confirming clean report compiling.
![PDF Document Overview](./images/pdf_report_preview.png)

---

## 🚀 Execution & Quick Start Setup

### 1. Local Pre-requisites Installation
Open your terminal environment and run the following command to download dependencies:
```bash
pip install -r requirements.txt
```

### 2. Launching the Simulation Data Engine
To execute the live sensor emulation script and publish variables directly to the cloud dashboard, run:
```bash
python main.py
```

### 3. Compiling the Compliance Report
To convert your accumulated local data spreadsheet metrics into a formal PDF report, execute:
```bash
python report_generator.py
```

---

## 📊 Sample Metrics Logging Output
Below is an example of the structured dataset compiled inside `data/bin_metrics_log.csv`:
```csv
timestamp,distance_cm,fill_percentage,status,alert
2026-06-13 15:00:10,28.0,6.7,EMPTY,CLEAR
2026-06-13 15:00:45,15.0,50.0,HALF-FULL,CLEAR
2026-06-13 15:01:02,3.5,88.3,FULL,ACTIVE (Needs Pickup!)
```

## 📈 Future System Improvements
*   **Low-Power Deep Sleep Mode:** Implement ESP32 deep-sleep cycles to run hardware on lithium batteries for years.
*   **GPS Fleet Route Optimization:** Integrate Dijkstra's algorithm to auto-route collection trucks only to bins marked `FULL`.
