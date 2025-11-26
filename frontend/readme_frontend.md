# Frontend — Hospital Management System

This document describes the frontend folder structure including the details of each directory and the tech stack used.

---

## Frontend Directory Structure

```
frontend/
├─ templates/
│  ├─ home.html     # top level landing page
│  ├─ login.html    # authentication page
│  ├─ dashboards/ 
│  │  └─ admin.html
│  ├─ headers/      # contains header fragments included across pages/*
│  │  ├─ admin_header.html
│  │  ├─ doctor_header.html
│  │  ├─ home_header.html
│  │  └─ patient_header.html
│  └─ pages/    # Each role consists of subsections for management of thier functions
│     ├─ admin/
│     │  ├─ appointments/
│     │  │  ├─ add_appointments.html
│     │  │  ├─ edit_appointment.html
│     │  │  ├─ manage_appointments.html
│     │  │  └─ view_appointments.html
│     │  ├─ departments/
│     │  │  ├─ add_department.html
│     │  │  ├─ edit_department.html
│     │  │  ├─ manage_departments.html
│     │  │  └─ view_departments.html
│     │  └─ doctors/
│     │     ├─ add_doctor.html
│     │     ├─ edit_doctor.html
│     │     ├─ manage_doctors.html
│     │     └─ view_doctors.html
│     │  └─ patients/
│     │     ├─ add_patient.html
│     │     ├─ edit_patient.html
│     │     ├─ manage_patients.html
│     │     └─ view_patients.html
│     ├─ doctors/
│     │  ├─ add_treatment.html
│     │  ├─ edit_appointment.html
│     │  ├─ patient_history.html
│     │  ├─ self_availability.html
│     │  ├─ view_appointments.html
│     │  └─ view_patients.html
│     └─ patients/
│        ├─ book_appointment.html
│        ├─ past_appointments.html
│        ├─ profile.html
│        ├─ reschedule_appointment.html
│        ├─ upcoming_appointments.html
│        ├─ view_appointments.html
│        ├─ view_doctors.html
│        └─ view_search_doctors.html
├─ static/
│  └─ assets/ # Contains images
│     ├─ appointments.jpg
│     ├─ departments.jpg
│     ├─ doctors.jpg
│     ├─ hms_bg.jpg
│     └─ patients.jpg
└─ readme_frontend.md            # (this file)

```

---

## How to run / view frontend during development

The frontend is server-rendered — it isn't a separate SPA. To view the UI:

1. Start the backend dev server (see `backend/readme_backend.md` or `backend/run.py`):

```bash
cd backend
source venv/bin/activate
python run.py
```

2. Open a browser at http://127.0.0.1:5000 — Flask will render templates from `frontend/templates/` and serve static assets from `frontend/static/`.

---

## Tech Stack

- HTML
- Jinja2
- Bootstrap CSS 
- Javascript