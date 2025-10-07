from flask import Blueprint, render_template
doctor_bp = Blueprint('doctor', __name__)

@doctor_bp.route('/doctor/dashboard')
def doctor_dashboard():
    return render_template('dashboards/doctor.html')

@doctor_bp.route('/doctor/view_appointments')
def doctor_view_appointments():
    return render_template('pages/doctors/view_appointments.html')

@doctor_bp.route('/doctor/view_patients')
def doctor_view_patients():
    return render_template('pages/doctors/view_patients.html')

@doctor_bp.route('/doctor/self_availability')
def doctor_self_availability():
    return render_template('pages/doctors/self_availability.html')