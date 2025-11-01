from flask import Blueprint, render_template

patient_bp = Blueprint('patient', __name__)
@patient_bp.route('/patient/dashboard')
def patient_dashboard():
    return render_template('dashboards/patient.html')

@patient_bp.route('/patient/book_appointments')
def patient_book_appointments():
    return render_template('pages/patients/book_appointments.html')

@patient_bp.route('/patient/view_appointments')
def patient_view_appointments():
    return render_template('pages/patients/view_appointments.html')

@patient_bp.route('/patient/view_doctors')
def patient_view_doctors():
    return render_template('pages/patients/view_doctors.html')