# Web Security Recon Lab (Python)

## Project Overview
This project demonstrates basic web security enumeration using DIRB and Python automation.

## Features
- Vulnerable test web app (Flask)
- Automated directory scanning using DIRB
- Result filtering
- Automated report generation

## Tech Stack
- Python
- Flask
- DIRB
- Linux / WSL

## Usage

### Start Vulnerable App
cd vulnerable_app
python app.py

### Run Scanner
cd scanner
python scanner.py http://localhost:3000

### Generate Report
python report_generator.py

## Disclaimer
This project is for educational and ethical security testing purposes only.
