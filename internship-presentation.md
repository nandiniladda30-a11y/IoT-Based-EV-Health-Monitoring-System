# Internship Project Presentation

## Slide 1 — Title

### IoT-Based Real-Time EV Health Monitoring System

**Domain:** Electric Vehicles | IoT | Embedded Systems | Battery Monitoring

**Internship:** EV Technology Internship  
**Organization:** Codec Technologies

---

## Slide 2 — Problem Statement

EV batteries operate under changing electrical and thermal conditions.

Without continuous monitoring, abnormal voltage, current or temperature conditions can reduce battery performance, reliability and safety.

**Problem:** Develop a system that can acquire and visualize important EV battery parameters in real time.

---

## Slide 3 — Objectives

- Monitor battery voltage.
- Monitor battery current.
- Calculate real-time power.
- Monitor battery temperature.
- Estimate SOC.
- Provide an indicative SOH.
- Display data on a real-time dashboard.
- Generate safety alerts.
- Establish an IoT communication pipeline.

---

## Slide 4 — Proposed Solution

A sensor-based ESP32 system collects battery measurements and transmits them over Wi-Fi to an API/cloud service.

The web dashboard converts the telemetry into understandable live values, graphs and battery-status alerts.

**Battery → Sensors → ESP32 → Wi-Fi → API/Cloud → Dashboard**

---

## Slide 5 — Hardware

- ESP32 DevKit
- INA219 / INA226 current sensor
- DS18B20 temperature sensor
- Safe low-voltage prototype battery
- Breadboard
- Jumper wires
- USB power supply

---

## Slide 6 — Software

- Arduino IDE
- ESP32 Arduino Core
- C/C++
- HTML
- CSS
- JavaScript
- Chart.js
- Python/Flask
- REST API
- JSON
- GitHub

---

## Slide 7 — Working Principle

1. Sensors acquire battery measurements.
2. ESP32 reads the sensor values.
3. Power is calculated from voltage and current.
4. SOC is estimated using the prototype model.
5. ESP32 connects to Wi-Fi.
6. Telemetry is packaged as JSON.
7. Data is sent to an API/cloud endpoint.
8. Dashboard displays live values.
9. Threshold logic generates warnings.

---

## Slide 8 — Dashboard

The dashboard displays:

- Voltage
- Current
- Power
- Temperature
- SOC
- SOH
- Energy used
- Battery status
- Historical trends
- Safety alerts

---

## Slide 9 — Example Telemetry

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

## Slide 10 — Results

The prototype demonstrates:

- Real-time parameter visualization.
- Automatic power calculation.
- Live graph updates.
- Battery warning/critical states.
- ESP32-to-API telemetry architecture.
- A foundation for cloud-connected EV monitoring.

---

## Slide 11 — Limitations

The current implementation is an academic prototype.

SOC/SOH calculations are simplified and should not be treated as production battery-management algorithms.

A real EV implementation requires certified BMS hardware, isolation, protection and vehicle-specific battery models.

---

## Slide 12 — Future Scope

- CAN bus integration
- Cell-level monitoring
- Advanced SOC algorithms
- Improved SOH estimation
- Cloud database
- Mobile application
- Predictive fault detection
- Machine-learning-based battery health prediction
- Remaining Useful Life prediction

---

## Slide 13 — Conclusion

The project demonstrates how **EV technology + embedded sensing + IoT + real-time visualization** can be combined into a practical battery monitoring platform.

It provides a strong foundation for advanced EV battery analytics and predictive monitoring.

---

## Slide 14 — Thank You

### Thank You

**Questions?**
