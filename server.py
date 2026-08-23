# Optional local API simulator for testing the dashboard.
# Install: pip install flask
# Run: python server.py
# Then set API_URL in dashboard/index.html to http://127.0.0.1:5000/api/latest

from flask import Flask, jsonify
import math, time, random

app = Flask(__name__)

@app.get("/api/latest")
def latest():
    t = time.time()
    voltage = 52 + math.sin(t/18)*1.4 + random.uniform(-0.15, 0.15)
    current = 7 + math.sin(t/10)*1.8 + random.uniform(-0.2, 0.2)
    temperature = 30 + math.sin(t/25)*2.2 + random.uniform(-0.4, 0.4)
    soc = max(0, min(100, 72 + math.sin(t/80)*8))
    return jsonify({
        "voltage": round(voltage, 2),
        "current": round(current, 2),
        "power": round(voltage*current, 2),
        "temperature": round(temperature, 2),
        "soc": round(soc, 1),
        "soh": 96.0
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
