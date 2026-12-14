# AWS DevOps Automation Pipeline

A learning project that starts with a small Flask application and will grow in
phases toward an automated, monitored AWS deployment.

## Phase 1: Flask application

The application exposes three JSON endpoints:

- `GET /` — welcome message, application name, and version.
- `GET /health` — application health status.
- `GET /info` — project description, version, and technologies.

## Requirements

- Python 3.10 or newer
- pip

## Run locally (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py -m flask --app app run --debug
```

Open <http://127.0.0.1:5000/> in a browser, or try `/health` and `/info`.
Stop the development server with `Ctrl+C`.

## Run the tests

```powershell
py -m pytest -v
```
