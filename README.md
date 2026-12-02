
# Linux Server Monitoring Dashboard V2.0

## Project Overview
A web-based Linux Server Monitoring Dashboard built using Python, Flask, SQLite, HTML, CSS, and JavaScript. It monitors system resources and displays real-time and historical data through interactive graphs.
## Live Demo

[Open Live Dashboard](https://linux-server-monitoring-dashboard.onrender.com)

Username:sai

Password:sainathsainath

Hosted on Render.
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
## Security Features

- User authentication
- Password hashing
- CSRF protection
- Protected dashboard and API routes
- Environment variables for sensitive configuration
- Sensitive files excluded using .gitignore
## Cloud Deployment

- Platform: Render
- WSGI Server: Gunicorn
- Deployment Source: GitHub
- Automatic database initialization during application startup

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
git clone https://github.com/Sai76-tech/-linux-server-monitoring-dashboard.git
cd -linux-server-monitoring-dashboard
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
## Dashboard Screenshots

All 17 screenshots of the Linux Server Monitoring Dashboard V2.0.

## Dashboard Screenshots

## Login Page

![Login Page](screenshots/Screenshot%202026-12-02%20140239.png)

### Screenshot 1
![Screenshot 1](screenshots/Screenshot%20From%202026-11-30%2016-21-20.png)

### Screenshot 2
![Screenshot 2](screenshots/Screenshot%20From%202026-11-30%2016-21-35.png)

### Screenshot 3
![Screenshot 3](screenshots/Screenshot%20From%202026-11-30%2016-21-50.png)

### Screenshot 4
![Screenshot 4](screenshots/Screenshot%20From%202026-11-30%2016-22-01.png)

### Screenshot 5
![Screenshot 5](screenshots/Screenshot%20From%202026-11-30%2016-22-16.png)

### Screenshot 6
![Screenshot 6](screenshots/Screenshot%20From%202026-11-30%2016-25-31.png)

### Screenshot 7
![Screenshot 7](screenshots/Screenshot%20From%202026-11-30%2016-25-44.png)

### Screenshot 8
![Screenshot 8](screenshots/Screenshot%20From%202026-11-30%2016-25-58.png)

### Screenshot 9
![Screenshot 9](screenshots/Screenshot%20From%202026-11-30%2016-26-08.png)

### Screenshot 10
![Screenshot 10](screenshots/Screenshot%20From%202026-11-30%2016-26-14.png)

### Screenshot 11
![Screenshot 11](screenshots/Screenshot%20From%202026-11-30%2016-26-34.png)

### Screenshot 12
![Screenshot 12](screenshots/Screenshot%20From%202026-11-30%2016-26-46.png)

### Screenshot 13
![Screenshot 13](screenshots/Screenshot%20From%202026-11-30%2016-26-54.png)

### Screenshot 14
![Screenshot 14](screenshots/Screenshot%20From%202026-11-30%2016-27-58.png)

### Screenshot 15
![Screenshot 15](screenshots/Screenshot%20From%202026-11-30%2016-28-09.png)

### Screenshot 16
![Screenshot 16](screenshots/Screenshot%20From%202026-11-30%2016-28-21.png)

### Screenshot 17
![Screenshot 17](screenshots/Screenshot%20From%202026-11-30%2016-29-14.png)
