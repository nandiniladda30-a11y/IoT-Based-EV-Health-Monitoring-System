# ⚡ IoT-Based Real-Time EV Health Monitoring System

<p align="center">
  <b>Real-Time Battery Monitoring • IoT • ESP32 • EV Technology</b><br>
  An internship project for monitoring key electric-vehicle battery parameters through an ESP32-powered sensing system and a real-time web dashboard.
</p>

<p align="center">
  <img src="docs/assets/dashboard-preview.svg" alt="EV Monitoring Dashboard Preview" width="900">
</p>

---

## 📌 Project Overview

Electric-vehicle batteries need continuous monitoring of electrical and thermal parameters to maintain performance, safety and reliability.

This project presents an **IoT-based real-time EV health monitoring system** that acquires battery data through sensors connected to an **ESP32**, processes the readings, and presents them through a responsive monitoring dashboard.

### 🎯 Objectives

- Monitor EV battery **voltage, current and temperature** in real time.
- Calculate instantaneous **power consumption**.
- Estimate **State of Charge (SOC)** for the prototype.
- Provide an indicative **State of Health (SOH)** value.
- Visualize live measurements using interactive graphs.
- Detect abnormal operating conditions and generate alerts.
- Build a foundation for future **BMS/CAN/AI-based predictive monitoring**.

---

## 🏗️ System Architecture

<p align="center">
  <img src="docs/assets/architecture.svg" alt="System Architecture" width="950">
</p>

### Data Flow

**Battery → Sensors → ESP32 → Wi-Fi → API/Cloud → Web Dashboard**

1. The battery is the monitored energy source.
2. Voltage, current and temperature sensors acquire measurements.
3. ESP32 reads and processes the sensor values.
4. ESP32 sends telemetry over Wi-Fi.
5. A backend/cloud API receives the telemetry.
6. The dashboard displays real-time values, graphs and alerts.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🔋 Voltage Monitoring | Real-time battery voltage measurement |
| ⚡ Current Monitoring | Measures battery current |
| 📐 Power Calculation | Calculates `Power = Voltage × Current` |
| 🌡️ Temperature Monitoring | Tracks battery temperature |
| 🔋 SOC Estimation | Prototype-level State of Charge estimation |
| ❤️ SOH Estimation | Indicative State of Health value |
| 📊 Live Dashboard | Responsive web interface |
| 📈 Historical Graphs | Voltage, current, temperature and power trends |
| 🚨 Safety Alerts | Warning/critical status based on thresholds |
| 📡 IoT Connectivity | ESP32 Wi-Fi telemetry |
| 🧪 Demo Mode | Dashboard can be demonstrated without hardware |

---

## 🔧 Hardware Requirements

| Component | Purpose |
|---|---|
| **ESP32 DevKit** | Main microcontroller and Wi-Fi connectivity |
| **INA219 / INA226** | Current and bus-voltage measurement |
| **DS18B20** | Battery temperature sensing |
| Battery / Low-voltage battery pack | Prototype energy source |
| Breadboard & jumper wires | Prototype connections |
| 5V USB supply | ESP32 power during development |

> ⚠️ **Safety:** This repository is intended for an academic/prototype implementation. Do **not** connect an ESP32, INA219 or other low-voltage module directly to an EV high-voltage traction battery. A real EV battery requires an appropriately rated BMS, isolation, protection, fusing and high-voltage measurement architecture.

---

## 💻 Software & Technologies

| Technology | Role |
|---|---|
| **Arduino IDE** | ESP32 firmware development |
| **ESP32 Arduino Core** | Microcontroller support |
| **C/C++** | Embedded firmware |
| **HTML5** | Dashboard structure |
| **CSS3** | Dashboard styling |
| **JavaScript** | Dashboard logic and real-time updates |
| **Chart.js** | Interactive data visualization |
| **Python + Flask** | Optional local API simulator |
| **REST / JSON** | Telemetry communication |
| **Git & GitHub** | Version control and project hosting |

---

## 📁 Repository Structure

```text
IoT-Based-EV-Health-Monitoring-System/
│
├── dashboard/
│   └── index.html
│
├── esp32/
│   └── esp32_ev_monitor.ino
│
├── python_simulator/
│   └── server.py
│
├── docs/
│   ├── project_plan.md
│   ├── architecture.svg
│   ├── dashboard-preview.svg
│   └── internship-presentation.md
│
├── README.md
└── requirements.txt
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/IoT-Based-EV-Health-Monitoring-System.git
cd IoT-Based-EV-Health-Monitoring-System
```

### 2. Run the dashboard

Open:

```text
dashboard/index.html
```

The dashboard starts in **Demo Mode**, allowing the project to be demonstrated without physical hardware.

### 3. Configure the API

Inside `dashboard/index.html`, update:

```javascript
const API_URL = "";
```

with your backend/cloud endpoint.

Expected JSON format:

```json
{
  "voltage": 52.4,
  "current": 7.2,
  "power": 377.28,
  "temperature": 31.5,
  "soc": 74.2,
  "soh": 96.0
}
```

---

## 🧪 Optional Local API Simulator

Install Flask:

```bash
pip install -r requirements.txt
```

Run:

```bash
python python_simulator/server.py
```

The simulator provides:

```text
http://127.0.0.1:5000/api/latest
```

Set the dashboard `API_URL` to that endpoint for local API testing.

---

## 🔌 ESP32 Setup

### Arduino libraries

Install these libraries from the Arduino IDE Library Manager:

- Adafruit INA219
- OneWire
- DallasTemperature

### Configure Wi-Fi

Open:

```text
esp32/esp32_ev_monitor.ino
```

Change:

```cpp
const char* WIFI_SSID = "YOUR_WIFI_NAME";
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD";
```

Then configure:

```cpp
const char* API_URL = "https://YOUR_SERVER/api/telemetry";
```

Upload the sketch to the ESP32.

---

## 📊 Dashboard

The dashboard provides:

- Battery voltage
- Battery current
- Power
- Temperature
- SOC
- SOH
- Energy used
- Battery status
- Voltage trend
- Current trend
- Temperature trend
- Power trend
- Safety alerts

<p align="center">
  <img src="docs/assets/dashboard-preview.svg" alt="Dashboard" width="900">
</p>

---

## 🔬 Measurement & Calculation Logic

### Power

```text
P = V × I
```

where:

- `P` = power in watts
- `V` = battery voltage in volts
- `I` = current in amperes

### Prototype SOC

The current prototype uses a voltage-based estimation model.

For an actual EV battery, SOC should be improved using:

- Coulomb counting
- Open-circuit-voltage correction
- Battery chemistry characteristics
- Temperature compensation
- BMS data

### SOH

The current SOH value is an indicative prototype value. A production implementation should estimate SOH from parameters such as:

- Available capacity
- Internal resistance
- Charge/discharge history
- Temperature history
- Cycle count

---

## 🚨 Safety & Engineering Limitations

This is an **academic prototype**, not a production EV battery management system.

For a real vehicle, the system should include:

- High-voltage isolation
- Certified BMS
- Cell-level voltage monitoring
- Over-current protection
- Over-voltage protection
- Under-voltage protection
- Thermal protection
- Properly rated connectors and fuses
- CAN communication with the vehicle/BMS
- Fault logging and fail-safe behavior

---

## 🔮 Future Scope

### Phase 2
- CAN bus / BMS integration
- Cell-level voltage monitoring
- Coulomb-counting SOC
- Improved SOH estimation
- Cloud database and historical analytics

### Phase 3
- GPS and vehicle telemetry
- Mobile application
- Battery fault classification
- Machine-learning-based predictive maintenance
- Remaining Useful Life (RUL) prediction
- Fleet-level EV monitoring

---

## 📅 Internship Development Plan

| Week | Work |
|---|---|
| **Week 1** | Sensor selection, wiring, calibration and ESP32 data acquisition |
| **Week 2** | Wi-Fi communication, API/cloud integration and telemetry |
| **Week 3** | Dashboard, charts, alerts and data validation |
| **Week 4** | Testing, documentation, presentation and final GitHub submission |

---

## 👩‍💻 Internship Project

**Project:** IoT-Based Real-Time EV Health Monitoring System  
**Domain:** Electric Vehicles • IoT • Embedded Systems • Battery Monitoring  
**Internship:** EV Technology Internship  
**Organization:** Codec Technologies

---

## 📄 Project Presentation

A ready-to-use internship presentation outline is available here:

[`docs/internship-presentation.md`](docs/internship-presentation.md)

It covers:

1. Title
2. Problem statement
3. Motivation
4. Objectives
5. Proposed solution
6. System architecture
7. Hardware
8. Software
9. Working principle
10. Dashboard
11. Results
12. Limitations
13. Future scope
14. Conclusion

---

## ⭐ Project Highlights

> **Build → Sense → Connect → Visualize → Analyze**

This project combines **EV technology, embedded systems, IoT communication, sensor integration and real-time visualization** into one practical monitoring platform.

---

## 📜 License

This project is intended for educational and internship purposes.
