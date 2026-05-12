# 🛡️ SOC Log Parser & Geo-Threat Intelligence Tool

## About This Project

This project is a simple SOC (Security Operations Center) log parser built with Python.

The tool reads system log files, detects repeated failed login attempts, and identifies suspicious IP addresses. It also uses the IP-API service to collect geolocation information about attackers such as their country and city.

The goal of this project is to simulate how SOC analysts investigate authentication attacks and suspicious activity in real-world environments.

---

## Features

- Parses raw log files automatically
- Detects multiple failed login attempts
- Identifies suspicious IP addresses
- Uses IP-API for threat intelligence enrichment
- Generates alerts for SOC investigation
- Creates an `alerts.txt` report file

---

## Tech Stack

- Python 3
- Requests library
- IP-API
- Works on macOS, Linux, and Windows

---

## Project Files

```bash
log-parser/
│
├── detective.py      # Main parser script
├── evidence.log      # Sample log file
├── alerts.txt        # Generated alert report
└── README.md
```

---

## How It Works

1. The script reads the `evidence.log` file
2. It searches for failed login attempts
3. It counts how many times an IP address fails authentication
4. If the failed attempts cross a threshold, the IP is flagged
5. The tool fetches geolocation data for the suspicious IP
6. Results are written into `alerts.txt`

---

## How to Run

### Clone the Repository

```bash
git clone https://github.com/nebumohan/log-parser.git
cd log-parser
```

### Install Dependencies

```bash
pip install requests
```

### Run the Script

```bash
python3 detective.py
```

---

## Example Output

```text
ALERT: Suspicious Activity Detected

IP Address: 192.168.1.10
Failed Attempts: 5
Country: United States
City: New York
```

---

## Why I Built This

I created this project to strengthen my SOC analysis and Python scripting skills. The project helped me understand:

- Log analysis
- Threat detection
- Basic threat intelligence enrichment
- Automation in cybersecurity workflows

---

## Future Improvements

- Add real-time log monitoring
- Export reports in JSON/CSV format
- Add email alerting
- Integrate with SIEM tools
- Visual dashboard for alerts
