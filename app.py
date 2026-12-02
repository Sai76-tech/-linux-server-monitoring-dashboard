import psutil
import socket
import platform
from datetime import datetime
import sqlite3
from pathlib import Path
import os
from flask import Flask, jsonify, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import check_password_hash
from dotenv import load_dotenv
from flask_wtf.csrf import CSRFProtect
from database import create_database

load_dotenv()

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
csrf = CSRFProtect(app)

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

AUTH_USERNAME = os.environ["AUTH_USERNAME"]
AUTH_PASSWORD_HASH = os.environ["AUTH_PASSWORD_HASH"]
DB_PATH = Path(__file__).resolve().parent / "monitoring.db"
create_database()
# Login Manager Configuration
login_manager = LoginManager()
login_manager.login_view = "login"
login_manager.init_app(app)


# Dashboard User
class DashboardUser(UserMixin):
    def __init__(self, username):
        self.id = username


@login_manager.user_loader
def load_user(user_id):
    if user_id == AUTH_USERNAME:
        return DashboardUser(user_id)

    return None

@login_manager.unauthorized_handler
def unauthorized():
    if request.path.startswith("/api/"):
        return jsonify({"error": "Authentication required"}), 401

    return redirect(url_for("login"))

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

# Login Page
@app.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("home"))

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if (
            username == AUTH_USERNAME
            and check_password_hash(AUTH_PASSWORD_HASH, password)
        ):
            user = DashboardUser(username)
            login_user(user)

            return redirect(url_for("home"))

        flash("Invalid username or password.")

    return render_template("login.html")

# Logout
@app.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))

# Home Page
@app.route("/")
@login_required
def home():
    return render_template("index.html")


# Historical Analytics API
@app.route("/api/history")
@login_required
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
@login_required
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
