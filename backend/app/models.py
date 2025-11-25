from .extensions import db
from flask_login import UserMixin
from datetime import datetime

# Admin Table
class Admin(UserMixin, db.Model):
    __tablename__ = "admins"
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(50), nullable=False, default='admin')
    def get_id(self):
        return f"admin-{self.id}"

# Department / Specialization
class Department(db.Model):
    __tablename__ = "departments"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    description = db.Column(db.Text)
    doctors = db.relationship('Doctor', backref='department', lazy=True, cascade = "all, delete")

# Doctor Table
class Doctor(UserMixin, db.Model):
    __tablename__ = "doctors"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    availability = db.Column(db.Text)
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'), nullable=False)
    appointments = db.relationship('Appointment', backref='doctor', lazy=True, cascade="all, delete", passive_deletes=True)
    is_blacklisted = db.Column(db.Boolean, default=False)
    role = db.Column(db.String(50), nullable=False, default='doctor')
    def get_id(self):
        return f"doctor-{self.id}"

# Patient Table
class Patient(UserMixin, db.Model):
    __tablename__ = "patients"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    phone = db.Column(db.String(15))
    appointments = db.relationship('Appointment', backref='patient', lazy=True, cascade="all, delete", passive_deletes=True)
    is_blacklisted = db.Column(db.Boolean, default=False)
    role = db.Column(db.String(50), nullable=False, default='patient')
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id', name="fk_doctor_id", ondelete="SET NULL"), nullable=True)
    medical_history = db.Column(db.Text, default="No prior medical history.")
    def get_id(self):
        return f"patient-{self.id}"

# Appointment Table
class Appointment(db.Model):
    __tablename__ = "appointments"
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id', ondelete="CASCADE"), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id', ondelete="CASCADE"), nullable=False)
    date = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    time = db.Column(db.Time, nullable=False)
    status = db.Column(db.String(20), default="Booked")  # Booked/Completed/Cancelled
    treatment = db.relationship('Treatment', backref='appointment', uselist=False, cascade="all, delete", passive_deletes=True)

# Treatment Table
class Treatment(db.Model):
    __tablename__ = "treatments"
    id = db.Column(db.Integer, primary_key=True)
    appointment_id = db.Column(db.Integer, db.ForeignKey('appointments.id'), nullable=False)
    diagnosis = db.Column(db.Text)
    prescription = db.Column(db.Text)
    treatment = db.Column(db.Text)
    notes = db.Column(db.Text)