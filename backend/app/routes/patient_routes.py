from flask import Blueprint, render_template
from flask_login import login_required, current_user
from flask import request, redirect, url_for, flash
from werkzeug.security import generate_password_hash
from ..models import Patient, Appointment, Doctor, Department
from ..extensions import db
from datetime import date, datetime

patient_bp = Blueprint('patient', __name__, url_prefix='/patient')

# Patient Dashboard
@patient_bp.route('/dashboard')
def patient_dashboard():
    return render_template('dashboards/patient.html')

# View Appointments
@patient_bp.route('/view_appointments')
@login_required
def view_appointments():
    appointments = Appointment.query.filter_by(
        patient_id=current_user.id
    ).order_by(Appointment.date.asc(), Appointment.time.asc()).all()

    return render_template(
        'pages/patients/view_appointments.html',
        appointments=appointments
    )

# Patient Profile 
@patient_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    # Only allow if the current user is a patient
    if current_user.role != 'patient':
        flash('Unauthorized access', 'danger')
        return redirect(url_for('main.index'))

    if request.method == 'POST':
        # Update profile info
        current_user.name = request.form['name']
        current_user.email = request.form['email']
        current_user.phone = request.form['phone']
        current_user.medical_history = request.form['medical_history']

        # Optional password change
        if request.form.get('password'):
            current_user.password = generate_password_hash(request.form['password'])

        db.session.commit()
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('patient.profile'))

    return render_template('pages/patients/profile.html', patient=current_user)

# View/Search Doctors
@patient_bp.route('/view_doctors', methods=['GET'])
@login_required
def view_doctors():
    search_name = request.args.get("name", "").strip()
    search_department = request.args.get("department", "").strip()
    doctors_query = Doctor.query.join(Department)

    # Filter by doctor name
    if search_name:
        doctors_query = doctors_query.filter(Doctor.name.ilike(f"%{search_name}%"))

    # Filter by department/specialization
    if search_department:
        doctors_query = doctors_query.filter(Department.name.ilike(f"%{search_department}%"))

    doctors = doctors_query.all()

    if not doctors:
        flash("No doctors found matching your search.", "warning")

    return render_template(
        "pages/patients/view_search_doctors.html",
        doctors=doctors,
        departments=Department.query.all()
    )


# Book Appointment with Doctor
@patient_bp.route('/book_appointment/<int:doctor_id>', methods=['GET', 'POST'])
@login_required
def book_appointment(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)

    if request.method == 'POST':
        date = request.form['date']
        time = request.form['time']

        # Convert string -> date/time
        date_obj = datetime.strptime(date, "%Y-%m-%d").date()
        time_obj = datetime.strptime(time, "%H:%M").time()

        # Prevent doctor double-booking at same time slot
        existing = Appointment.query.filter_by(
            doctor_id=doctor.id,
            date=date_obj,
            time=time_obj
        ).first()

        if existing:
            flash("This time slot is already booked for this doctor.", "danger")
            return redirect(url_for('patient.book_appointment', doctor_id=doctor.id))

        # Create appointment
        new_appointment = Appointment(
            patient_id=current_user.id,
            doctor_id=doctor.id,
            date=date_obj,
            time=time_obj,
            status="Booked"
        )
        db.session.add(new_appointment)
        db.session.commit()

        flash("Appointment booked successfully!", "success")
        return redirect(url_for('patient.view_appointments'))

    return render_template(
        'pages/patients/book_appointment.html',
        doctor=doctor
    )

# Reschedule Appointment
@patient_bp.route('/reschedule_appointment/<int:appointment_id>', methods=['GET', 'POST'])
@login_required
def reschedule_appointment(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)

    if appointment.patient_id != current_user.id:
        flash("Unauthorized access.", "danger")
        return redirect(url_for('patient.patient_view_appointments'))

    doctor = appointment.doctor

    if request.method == 'POST':
        date = request.form['date']
        time = request.form['time']

        date_obj = datetime.strptime(date, "%Y-%m-%d").date()
        time_obj = datetime.strptime(time, "%H:%M").time()

        # Check if doctor is already booked at this new slot
        existing = Appointment.query.filter_by(
            doctor_id=doctor.id,
            date=date_obj,
            time=time_obj
        ).first()

        if existing:
            flash("This time slot is already booked.", "danger")
            return redirect(url_for('patient.reschedule_appointment', appointment_id=appointment.id))

        # Update appointment
        appointment.date = date_obj
        appointment.time = time_obj
        db.session.commit()

        flash("Appointment rescheduled successfully!", "success")
        return redirect(url_for('patient.patient_view_appointments'))

    return render_template(
        'pages/patients/reschedule_appointment.html',
        appointment=appointment,
        doctor=doctor
    )

# Cancel Appointment
@patient_bp.route('/cancel_appointment/<int:appointment_id>', methods=['POST'])
@login_required
def cancel_appointment(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)

    if appointment.patient_id != current_user.id:
        flash("Unauthorized access.", "danger")
        return redirect(url_for('patient.patient_view_appointments'))

    appointment.status = "Cancelled"
    db.session.commit()
    flash("Appointment cancelled successfully.", "success")
    return redirect(url_for('patient.patient_view_appointments'))

# Upcoming Appointments
@patient_bp.route('/upcoming_appointments')
@login_required
def upcoming_appointments():
    today = date.today()
    appointments = Appointment.query.filter(
        Appointment.patient_id == current_user.id,
        Appointment.date >= today
    ).order_by(Appointment.date.asc(), Appointment.time.asc()).all()

    return render_template(
        'pages/patients/upcoming_appointments.html',
        appointments=appointments
    )

# Past Appointments
@patient_bp.route('/past_appointments')
@login_required
def past_appointments():
    today = date.today()
    past_appts = Appointment.query.filter(
        Appointment.patient_id == current_user.id,
        Appointment.date < today
    ).order_by(Appointment.date.desc(), Appointment.time.desc()).all()

    return render_template(
        'pages/patients/past_appointments.html',
        appointments=past_appts
    )

