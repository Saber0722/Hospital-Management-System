from httpx import request
from flask import Blueprint, render_template, flash, redirect, url_for
from flask_login import login_required, current_user
from ..extensions import db
from ..models import Doctor, Patient, Appointment, Treatment
doctor_bp = Blueprint('doctor', __name__)

@doctor_bp.route('/doctor/dashboard')
@login_required
def doctor_dashboard():
    return render_template('dashboards/doctor.html')


# View Apppointments
@doctor_bp.route('/doctor/view_appointments')
# @login_required
def doctor_view_appointments():
    if current_user.role != 'doctor':
        flash("Access Denied", "danger")
        return redirect(url_for('doctor.doctor_dashboard'))
    appointments = Appointment.query.filter_by(doctor_id=current_user.id).all()
    return render_template('pages/doctors/view_appointments.html', appointments=appointments)

# Edit Appointment
@doctor_bp.route('/doctor/edit_appointment/<int:appointment_id>', methods=['GET', 'POST'])
@login_required
def manage_treatment(appointment_id):
    if current_user.role != 'doctor':
        flash("Access Denied", "danger")
        return redirect(url_for('doctor.doctor_dashboard'))

    appointment = Appointment.query.get_or_404(appointment_id)
    treatment = appointment.treatment

    if request.method == 'POST':
        diagnosis = request.form.get('diagnosis')
        prescription = request.form.get('prescription')
        treatment_text = request.form.get('treatment')
        notes = request.form.get('notes')
        if treatment:
            treatment.diagnosis = diagnosis
            treatment.prescription = prescription
            treatment.treatment = treatment_text
            treatment.notes = notes
            flash("Treatment updated successfully!", "success")
        else:
            new_treatment = Treatment(
                appointment_id=appointment.id,
                diagnosis=diagnosis,
                prescription=prescription,
                treatment=treatment_text,
                notes=notes
            )
            db.session.add(new_treatment)
            flash("Treatment added successfully!", "success")
        db.session.commit()
        return redirect(url_for('doctor_bp.view_appointments'))

    return render_template('doctor/edit_appointment.html', appointment=appointment, treatment=treatment)

@doctor_bp.route('/doctor/view_patients')
@login_required
def doctor_view_patients():
    if current_user.role != 'doctor':
        flash("Access Denied", "danger")
        return redirect(url_for('main.index'))
    patients = Patient.query.filter_by(doctor_id=current_user.id).all()
    return render_template('pages/doctors/view_patients.html', patients=patients)

@doctor_bp.route('/doctor/self_availability')
@login_required
def doctor_self_availability():
    return render_template('pages/doctors/self_availability.html')