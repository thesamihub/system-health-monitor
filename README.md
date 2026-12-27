# System Health Monitor

A Python-based system monitoring tool that collects and reports system health information.

## Features

- Monitor CPU usage.
- Monitor memory usage.
- Monitor disk usage.
- Monitor network download and upload speeds.
- Generate a system health report.
- Record report generation date and time.
- Log monitoring information.
- Automated testing using pytest.

## Technologies Used

- Python
- psutil
- pytest
- Linux / WSL Ubuntu

## Installation

Clone the repository:

```bash
git clone [YOUR_REPOSITORY_URL]https://github.com/thesamihub/system-health-monitor.git)
```

Navigate to the project folder:

```bash
cd system-health-monitor
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python main.py
```

## Run Tests

```bash
python -m pytest -v
```

## Project Structure

```text
system-health-monitor/
├── main.py
├── monitor.py
├── config.py
├── requirements.txt
├── tests/
│   └── test_monitor.py
├── logs/
└── reports/
```

## Purpose

This project was built to practice Python programming, system monitoring, logging, exception handling, automated testing, and DevOps fundamentals.
