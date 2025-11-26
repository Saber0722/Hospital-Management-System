# Hospital Management System

A simple, modular Hospital Management System built with Flask (Python) for the backend and server-rendered Jinja templates for the frontend. This repository contains the backend application, migrations, and frontend templates used to manage departments, doctors, patients, appointments and treatments.

---

## Key features
- Manage departments, doctors, patients
- Book, reschedule, and view appointments
- Doctor availability and patient treatment records
- Simple seeded dataset for development and demo

---

## Tech stack
- Python 3.10+ and Flask
- SQLAlchemy for ORM and database models
- Alembic / Flask-Migrate for schema migrations
- Jinja2 templates and static assets served by Flask

---

## Quick directory overview
Below is the top-level structure you will find in this repository (trimmed for clarity):

```
README.md
backend/
  ├─ run.py                # App entrypoint (python run.py)
  ├─ requirements.txt      # Python dependencies
  ├─ seed.py               # Populate database with sample data
  ├─ config.py             # App configuration
  ├─ migrations/           # Alembic migrations
  └─ app/
      ├─ __init__.py       # create_app factory
      ├─ extensions.py     # db, login, etc.
      ├─ models.py         # SQLAlchemy models
      └─ routes/           # Flask route handlers (admin, doctor, patient, login, home)
frontend/
  ├─ templates/            # Jinja2 templates for pages and headers
  └─ static/               # CSS, JS, images
```

Note: The application is organized so the Flask app and templates live together; the `frontend/` folder contains page templates and static assets rendered by Flask.

---

## Prerequisites
- Python 3.11 or newer (3.8+ may work but 3.10+ is recommended)
- pip
- A database supported by SQLAlchemy (SQLite is fine for local development)

---

## Setup — development (Linux / bash)
1. Create and activate a virtual environment

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
```

2. Install Python dependencies

```bash
pip install -r requirements.txt
```

3. Configure environment variables

You can use environment variables or the `instance/` folder for runtime configuration. Common variables:

- SECRET_KEY=your-secret-ket
- DATABASE_URL (if you prefer a non-default DB)


4. Seed the database with sample data (optional but useful for development)

```bash
python seed.py
```

5. Run the application

```bash
python run.py
# By default the app runs on http://127.0.0.1:5000
```

The repository's `backend/run.py` uses the `create_app` factory when executed directly, so `python run.py` is the simplest way to start the development server.

---

## How to use the app (local)
- Open a browser and navigate to http://127.0.0.1:5000
- Use the UI in `frontend/templates/` — there are templates and pages organized under `frontend/templates/pages/` for admin, doctors and patients.

---

## Useful scripts
- `python run.py` — start the development server
- `python seed.py` — add sample departments, doctors, patients, appointments, and treatments
- `flask db migrate` / `flask db upgrade` — migration commands if using Flask-Migrate (set `FLASK_APP=run.py`)

---

## Troubleshooting
- If you see import errors, make sure you're running commands from the `backend/` folder (or set PYTHONPATH accordingly) and the virtualenv is active.
- If migrations fail, confirm your `DATABASE_URL` or `instance/` DB file is writable.
- For port conflicts, change the host/port in `run.py` or set environment variables before launching.

---

## More details
- For more details regarding the backend, please check the [readme_backend.md](backend/readme_backend.md).
- For more details regarding the frontend, please check the [readme_frontend.md](frontend/readme_frontend.md).

---

## Contributing
Contributions are welcome. Please open issues for bugs or feature requests and create pull requests for changes. Follow typical git-flow and include tests for new behavior.

---

## License
This project is under MIT License