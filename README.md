
# Linux Server Monitoring Dashboard V2.0

## Project Overview
A web-based Linux Server Monitoring Dashboard built using Python, Flask, SQLite, HTML, CSS, and JavaScript. It monitors system resources and displays real-time and historical data through interactive graphs.

## Features
- Live CPU usage monitoring
- RAM usage monitoring
- Disk usage monitoring
- Network upload and download monitoring
- System uptime monitoring
- Interactive Chart.js graphs
- Live monitoring with 3-second refresh
- Historical monitoring:
  - Last 1 Hour
  - Last 24 Hours
  - Last 7 Days
- SQLite database for storing monitoring records
- Flask-based REST API

## Technologies Used
- Ubuntu Linux
- Python
- Flask
- SQLite
- HTML5
- CSS3
- JavaScript
- Chart.js
- Git and GitHub

## Project Structure

```text
monitoring-dashboard/
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── dashboard.js
```

## Installation and Setup

### 1. Clone the repository
```bash
git clone YOUR_REPOSITORY_URL
cd YOUR_REPOSITORY_NAME
```

### 2. Create a virtual environment
```bash
python3 -m venv venv
```

### 3. Activate virtual environment
```bash
source venv/bin/activate
```

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the application
```bash
python3 app.py
```

### 6. Open the dashboard

Open your browser and visit:

http://127.0.0.1:5000

## Monitoring Modes

- **LIVE:** Displays the latest 20 readings and refreshes every 3 seconds.
- **Last 1 Hour:** Displays historical monitoring data for one hour.
- **Last 24 Hours:** Displays historical monitoring data for 24 hours.
- **Last 7 Days:** Displays historical monitoring data for seven days.

Historical modes remain frozen until another mode is selected.

## Learning Outcomes
- Linux server monitoring
- Python application development
- Flask web framework
- REST API development
- SQLite database integration
- Frontend and backend integration
- Real-time data visualization
- Git and GitHub version control

## Project Version
Version 2.0
