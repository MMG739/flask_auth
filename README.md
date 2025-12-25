# Flask Auth

A minimal Flask-based authentication app with login and a dashboard.

## Overview
- Simple Flask app structured with templates and static assets.
- Includes an `instance/` folder for local config or secrets.
- Pages: base layout, login, and dashboard.

## Project Structure
- `app.py` — Main Flask application entry point.
- `api_key.py` — Helper(s) for API keys or config.
- `templates/` — HTML templates (`base.html`, `login.html`, `dashboard.html`).
- `static/css/styles.css` — Styles.
- `instance/` — Local config, secrets, and files (ignored by Git).

## Prerequisites
- Python 3.10+ (Windows)
- PowerShell

## Setup (Windows PowerShell)
```powershell
# From the project root
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install Flask (and any other dependencies your app requires)
pip install flask

# (Optional) Freeze installed packages
pip freeze > requirements.txt
```

## Running the App
You can run using Flask's CLI or directly with Python.

### Option 1: Flask CLI
```powershell
$env:FLASK_APP = "app.py"
$env:FLASK_ENV = "development"  # optional: enables reloader & debug
flask run
```
Visit: http://127.0.0.1:5000

### Option 2: Python script
```powershell
python app.py
```

## Environment & Secrets
- Store secrets and local config in `instance/` or a `.env` file (not committed).
- Common environment variables:
  - `SECRET_KEY` — Flask session secret.
  - `FLASK_APP=app.py` — App entry for Flask CLI.
  - `FLASK_ENV=development` — Enable debug mode.

## Git Hygiene
This repo uses a Python/Flask-friendly `.gitignore` to avoid committing caches, venvs, logs, and local instance files.

## Next Steps
- Add a `requirements.txt` capturing all dependencies.
- Document any auth flows, user models, and test steps.
- Consider `.env` via `python-dotenv` for local development.
