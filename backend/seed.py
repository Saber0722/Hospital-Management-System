from app import create_app
from app.extensions import db
from app.models import Department, Doctor, Patient, Appointment, Treatment
from werkzeug.security import generate_password_hash
from datetime import datetime, time
import random

app = create_app()

with app.app_context():

    print("\n🌱 Safe database seeding started...\n")

    # ------------------------------------------------------
    # 1. Departments (Skip if exists)
    # ------------------------------------------------------
    dept_names = [
        "Cardiology", "Neurology", "Orthopedics", "Pediatrics", "Dermatology",
        "General Medicine", "ENT", "Gastroenterology", "Urology", "Psychiatry"
    ]

    departments = []
    for name in dept_names:
        dept = Department.query.filter_by(name=name).first()
        if not dept:
            dept = Department(
                name=name,
                description=f"Department of {name} specializing in advanced care."
            )
            db.session.add(dept)
        departments.append(dept)

    db.session.commit()
    print("✔ Departments ready.")

    # ------------------------------------------------------
    # 2. Doctors (Skip if email exists)
    # ------------------------------------------------------
    doctor_data = [
        ("Dr. Arjun Mehta", "arjun@hospital.com"),
        ("Dr. Riya Sharma", "riya@hospital.com"),
        ("Dr. Kabir Singh", "kabir@hospital.com"),
        ("Dr. Neha Patel", "neha@hospital.com"),
        ("Dr. Farhan Khan", "farhan@hospital.com"),
        ("Dr. Sneha Desai", "sneha@hospital.com"),
        ("Dr. Rohit Verma", "rohit@hospital.com"),
        ("Dr. Meera Nair", "meera@hospital.com"),
        ("Dr. Arvind Rao", "arvind@hospital.com"),
        ("Dr. Kriti Malhotra", "kriti@hospital.com"),
    ]

    doctors = []
    for i, (name, email) in enumerate(doctor_data):
        doc = Doctor.query.filter_by(email=email).first()
        if not doc:
            doc = Doctor(
                name=name,
                email=email,
                password=generate_password_hash("doctor123"),
                department_id=departments[i].id,
                availability="Available"
            )
            db.session.add(doc)
        doctors.append(doc)

    db.session.commit()
    print("✔ Doctors ready.")

    # ------------------------------------------------------
    # 3. Patients (Skip if email exists)
    # ------------------------------------------------------
    patient_data = [
        ("Raj Kumar", "raj@example.com"),
        ("Anita Desai", "anita@example.com"),
        ("Sumit Verma", "sumit@example.com"),
        ("Priya Nair", "priya@example.com"),
        ("Vikram Rao", "vikram@example.com"),
        ("Reena Gupta", "reena@example.com"),
        ("Harsh Tiwari", "harsh@example.com"),
        ("Asha Menon", "asha@example.com"),
        ("Rohan Patil", "rohan@example.com"),
        ("Sana Qureshi", "sana@example.com"),
    ]

    patients = []
    for name, email in patient_data:
        pat = Patient.query.filter_by(email=email).first()
        if not pat:
            pat = Patient(
                name=name,
                email=email,
                password=generate_password_hash("patient123"),
                phone=f"9{random.randint(100000000,999999999)}",
                doctor_id=random.choice(doctors).id,
                medical_history="No major medical history."
            )
            db.session.add(pat)
        patients.append(pat)

    db.session.commit()
    print("✔ Patients ready.")

    # ------------------------------------------------------
    # 4. Appointments (Skip if already assigned to patient)
    # ------------------------------------------------------
    appointments = []
    for i, patient in enumerate(patients):
        appt = Appointment.query.filter_by(patient_id=patient.id).first()
        if not appt:
            appt = Appointment(
                patient_id=patient.id,
                doctor_id=random.choice(doctors).id,
                date=datetime.today().date(),
                time=time(9 + (i % 8), 30),
                status="Completed" if i % 3 == 0 else "Booked"
            )
            db.session.add(appt)
        appointments.append(appt)

    db.session.commit()
    print("✔ Appointments ready.")

    # ------------------------------------------------------
    # 5. Treatments (Always replace existing)
    # ------------------------------------------------------
    treatment_data = [
        ("Hypertension Stage 1", "Amlodipine 5 mg daily", "BP monitoring + diet changes", "Follow-up in 4 weeks."),
        ("Migraine", "Sumatriptan 50 mg PRN", "Stress + sleep management", "Improvement noted."),
        ("Osteoarthritis Knee", "Ibuprofen 400 mg BID", "Physiotherapy", "Pain slightly improving."),
        ("Allergic Rhinitis", "Cetirizine 10 mg daily", "Avoid allergens", "Symptoms controlled."),
        ("Eczema", "Hydrocortisone cream BID", "Moisturizers", "Skin improving."),
        ("GERD", "Omeprazole 20 mg daily", "Avoid spicy food", "Heartburn reduced."),
        ("Acute Tonsillitis", "Amoxicillin 625 mg TID", "Warm saline gargles", "Swelling reducing."),
        ("IBS", "Dicyclomine 20 mg BID", "Fiber diet", "Less abdominal pain."),
        ("UTI", "Nitrofurantoin 100 mg BID", "Hydration", "Burning reduced."),
        ("Anxiety Disorder", "Sertraline 50 mg daily", "CBT therapy", "Sleep better."),
    ]

    for appt, (dx, rx, tx, notes) in zip(appointments, treatment_data):
        old = Treatment.query.filter_by(appointment_id=appt.id).first()
        if old:
            db.session.delete(old)

        new = Treatment(
            appointment_id=appt.id,
            diagnosis=dx,
            prescription=rx,
            treatment=tx,
            notes=notes,
        )
        db.session.add(new)

    db.session.commit()
    print("✔ Treatments updated with realistic notes.")

    print("\n✅ Safe database seeding completed successfully!\n")
