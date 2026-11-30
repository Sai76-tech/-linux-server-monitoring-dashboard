from flask import Flask, jsonify, render_template, request
import psutil
import socket
import platform
from datetime import datetime
import sqlite3
from pathlib import Path

app = Flask(__name__)
DB_PATH = Path(__file__).resolve().parent / "monitoring.db"

# Save Metrics in SQLite Database
def save_metrics(data):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO metrics (
            cpu_usage,
            ram_usage,
            disk_usage,
            upload_speed,
            download_speed
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        data["cpu_usage"],
        data["ram_usage"],
        data["disk_usage"],
        data["upload_speed"],
        data["download_speed"]
    ))

    connection.commit()
    connection.close()


# Network Baseline
previous_sent = psutil.net_io_counters().bytes_sent
previous_received = psutil.net_io_counters().bytes_recv
previous_time = datetime.now().timestamp()


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Historical Analytics API
@app.route("/api/history")
def history():

    hours = request.args.get("hours", default=1, type=int)

    if hours not in [1, 24, 168]:
        return jsonify({
            "error": "Invalid time range"
        }), 400

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM metrics
        WHERE timestamp >= datetime('now', ?)
        ORDER BY id ASC
    """, (f"-{hours} hours",))

    records = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return jsonify(records)


# Live Server Metrics API
@app.route("/api/metrics")
def metrics():

    global previous_sent, previous_received, previous_time

    uptime_seconds = int(
        datetime.now().timestamp() - psutil.boot_time()
    )

    network = psutil.net_io_counters()
    current_time = datetime.now().timestamp()

    time_diff = max(current_time - previous_time, 0.001)

    upload_speed = (
        network.bytes_sent - previous_sent
    ) / time_diff / 1024

    download_speed = (
        network.bytes_recv - previous_received
    ) / time_diff / 1024

    previous_sent = network.bytes_sent
    previous_received = network.bytes_recv
    previous_time = current_time

    data = {
        "hostname": socket.gethostname(),
        "uptime_seconds": uptime_seconds,
        "os": platform.system() + " " + platform.release(),
        "cpu_cores": psutil.cpu_count(logical=True),

        "cpu_usage": psutil.cpu_percent(interval=1),

        "total_ram": round(
            psutil.virtual_memory().total / (1024 ** 3), 2
        ),

        "ram_usage": psutil.virtual_memory().percent,

        "disk_usage": psutil.disk_usage("/").percent,

        "total_disk": round(
            psutil.disk_usage("/").total / (1024 ** 3), 2
        ),

        "network_sent": round(
            network.bytes_sent / (1024 ** 2), 2
        ),

        "network_received": round(
            network.bytes_recv / (1024 ** 2), 2
        ),

        "upload_speed": round(upload_speed, 2),
        "download_speed": round(download_speed, 2),

        "ram_available": round(
            psutil.virtual_memory().available / (1024 ** 3), 2
        )
    }

    save_metrics(data)

    return jsonify(data)


# Run Flask Application
if __name__ == "__main__":
    app.run(debug=True)
