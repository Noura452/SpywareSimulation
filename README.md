# Spyware Simulation — Safe Telemetry Lab

## Overview

This project is a controlled cybersecurity laboratory simulation
developed for educational and defensive research purposes.

The project demonstrates a telemetry agent that collects limited
system information and sends it to a localhost Flask server.

## Architecture

Agent -> Local HTTP API -> SQLite Database -> Dashboard

## Components

### Agent
Collects:
- Hostname
- Username
- Operating system information
- Local IP address
- CPU usage
- RAM usage
- Boot time
- Timestamp
- Agent identifier

### Local Server
A Flask application that:
- Receives telemetry
- Validates incoming data
- Stores records in SQLite
- Provides API endpoints

### Dashboard
Displays collected telemetry and agent information.

## Installation

Create a virtual environment:

    python -m venv venv

Activate it on Windows:

    venv\Scripts\activate

Install dependencies:

    pip install -r requirements.txt

## Running the Project

Start the local server:

    python server\server.py

Then run the agent in another terminal:

    python agent\agent.py

Open the dashboard:

    http://127.0.0.1:5000

## Security Testing

The project was evaluated in a controlled laboratory environment.

Testing included:
- Functional telemetry testing
- Host artifact analysis
- Network indicator analysis
- Microsoft Defender Antivirus analysis
- Controlled before/after hardening comparison
- EDR capability research

Full Microsoft Defender for Endpoint EDR validation was not available
in the lab environment. No EDR bypass is claimed.

## Safety

This project is intended only for controlled, authorized,
educational laboratory use.

The implementation is configured for localhost communication and
does not disable or bypass endpoint security controls.