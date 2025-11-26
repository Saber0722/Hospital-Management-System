# Backend — Hospital Management System

This document describes the backend folder: its full recursive structure, environment configuration, database initialization/migrations, seeding and how to run the Flask app for development.

---
## Backend Directory Structure 

```
backend/
├─ run.py                       # App entrypoint (python run.py)
├─ requirements.txt             # Python dependencies
├─ config.py                    # Application configuration module
├─ seed.py                      # Script to populate database with sample data
├─ readme_backend.md            # (this file)
├─ migrations/                  # Alembic / Flask-Migrate 
├─ app/
│  ├─ __init__.py                # create_app factory (to initialise db)
│  ├─ extensions.py              # db, login manager
│  ├─ models.py                  # SQLAlchemy models (Department, Doctor, Patient, Appointment, Treatment, Admin)
│  └─ routes/
│      ├─ admin_routes.py
│      ├─ doctor_routes.py
│      ├─ home_routes.py
│      ├─ login_route.py
│      └─ patient_routes.py
├─ instance/                    # contains sqlite db (will be created the first time when u run the app)
├─ .env

```
---

## Recommended `.env`
Create a file named `.env` inside `backend/` (add to .gitignore) with values for local development:

```
SECRET_KEY=change_this_to_a_secure_value
DATABASE_URL=sqlite:///../instance/hospital.db  # example using sqlite in the instance folder
```

Or use an absolute path for `DATABASE_URL`

---

## Setup & running the backend
1. Create and activate a Python virtual environment (from `backend/`):

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. Create or configure `.env` 

Create `backend/.env` with the example keys (SECRET_KEY, DATABASE_URL). The app's `config.py` reads environment variables — if your project uses `python-dotenv`, it will auto-load `.env`.

3. **To initialise db for the first time(`to create instance/*`)** 
 
 Open `__init__.py` in your code editor and uncomment the line in line number 43 which says `Uncomment if you want to create tables without migrations i.e. for the first time` i.e.

 ```python
 with app.app_context():
        # db.create_all() # Uncomment if you want to create tables without migrations i.e. for the first time
        # Defining Admin Credentials
 ```

 **Note** - Please comment the line again after the database has been created to not run into errors after db has been created and you can safely use alembic migrations to modify the newly created db.



3. Using Alembic/Flask Migrations

**Run the following for the first time**

```bash
flask db init # To initialise the migrations folder
```

Then use migrations after making modifications in `models.py` as:

```bash
flask db migrate -m "your migrate message"
```

Then upgrade the db using:

```bash
flask db upgrade # To apply the changes
```

To downgrade the db incase of errors:

```bash
flask db downgrade
```

4. Seed the database with sample data (optional)

The repository provides `seed.py` which uses the application context to safely create departments, doctors, patients, appointments and treatments. Run:

```bash
python seed.py
```

The script is idempotent for many entities (it skips if objects already exist) and prints progress.

5. Run the development server

```bash
python run.py
# defaults: http://127.0.0.1:5000 and debug=True (as run.py calls app.run(debug=True))
```

6. Access the app

Open your browser at http://127.0.0.1:5000

## Notes / troubleshooting
- If you get import errors, confirm you're running commands from the `backend/` directory with the virtualenv activated.
- Ensure `DATABASE_URL` points to a writable location (if using sqlite, ensure `instance/` exists and is writeable).
- If migrations report no changes or fail, confirm the correct `FLASK_APP` and environment. You can also inspect `migrations/versions/` for created migration scripts.
- If your app doesn't auto-load `.env`, you can use `python-dotenv` (add to requirements) or export env vars in your shell.
