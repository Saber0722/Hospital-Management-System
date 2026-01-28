from flask import Blueprint, render_template, flash, redirect, url_for, request
from flask_login import login_required, current_user
from ..extensions import db
from ..models import Doctor, Patient, Appointment, Treatment
from datetime import datetime, timedelta
import json
doctor_bp = Blueprint('doctor', __name__, url_prefix='/doctor')

@doctor_bp.route('/dashboard')
@login_required
def doctor_dashboard():
    return render_template('dashboards/doctor.html')


# View Appointments
@doctor_bp.route('/appointments', methods=['GET'])
@login_required
def doctor_view_appointments():
    print("DEBUG doctor login:", current_user.__class__.__name__, getattr(current_user, 'role', None))

    # To ensure only doctors can access
    if current_user.role != 'doctor':
        return "Access Denied", 403

    status_filter = request.args.get('status', 'All')
    query = Appointment.query.filter_by(doctor_id=current_user.id)
    if status_filter != 'All':
        query = query.filter(Appointment.status == status_filter)
    appointments = query.order_by(Appointment.date.asc(), Appointment.time.asc()).all()
    print(f"Doctor ID: {current_user.id}")
    print(f"Appointments found: {len(appointments)}")
    return render_template(
        'pages/doctors/view_appointments.html',
        appointments=appointments,
        status_filter=status_filter
    )



# Update Appointment Status (Confirmed / Completed / Cancelled)
@doctor_bp.route('/appointments/update_status/<int:appointment_id>', methods=['POST'])
@login_required
def doctor_update_appointment_status(appointment_id):
    if current_user.role != 'doctor':
        return "Access Denied", 403

    appointment = Appointment.query.get_or_404(appointment_id)
    if appointment.doctor_id != current_user.id:
        return "Unauthorized", 403

    new_status = request.form.get('status').capitalize()
    valid_statuses = ['Completed', 'Cancelled', 'Booked']

    if new_status not in valid_statuses:
        flash("Invalid status update.", "danger")
        return redirect(url_for('doctor.doctor_view_appointments'))

    appointment.status = new_status
    db.session.commit()
    flash(f"Appointment marked as {new_status}.", "success")
    return redirect(url_for('doctor.doctor_view_appointments'))


# View Patients assigned to the Doctor
@doctor_bp.route('/view_patients')
@login_required
def doctor_view_patients():
    if current_user.role != 'doctor':
        flash("Access Denied", "danger")
        return redirect(url_for('main.index'))
    patients = (
        db.session.query(Patient)
        .join(Appointment, Appointment.patient_id == Patient.id)
        .filter(Appointment.doctor_id == current_user.id)
        .distinct()
        .all()
    )

    return render_template('pages/doctors/view_patients.html', patients=patients)

# View Patient Medical History
@doctor_bp.route('/patient/<int:patient_id>/history')
@login_required
def view_patient_history(patient_id):
    if current_user.role != 'doctor':
        flash("Access Denied", "danger")
        return redirect(url_for('main.index'))
    valid_patient = (
        db.session.query(Patient)
        .join(Appointment, Appointment.patient_id == Patient.id)
        .filter(
            Patient.id == patient_id,
            Appointment.doctor_id == current_user.id
        )
        .first()
    )
    if not valid_patient:
        flash("Patient not found or not assigned to you.", "danger")
        return redirect(url_for('doctor.doctor_view_patients'))

    return render_template('pages/doctors/patient_history.html', patient=valid_patient)



# Set Doctor Availability
@doctor_bp.route('/self_availability', methods=['GET', 'POST'])
@login_required
def doctor_self_availability():
    if current_user.role != 'doctor':
        flash("Access Denied", "danger")
        return redirect(url_for('home.home'))

    doctor = Doctor.query.get(current_user.id)

    if request.method == 'POST':
        mode = request.form.get("mode", "simple")

        if mode == "simple":
            doctor.availability = request.form.get("availability_simple", "")
        else:
            days = request.form.getlist("day[]")
            start_times = request.form.getlist("start_time[]")
            end_times = request.form.getlist("end_time[]")
            schedule = []
            for d, s, e in zip(days, start_times, end_times):
                if d and s and e:
                    schedule.append({
                        "day": d,
                        "start": s,
                        "end": e
                    })
            doctor.availability = json.dumps(schedule)

        db.session.commit()
        flash("Availability updated!", "success")
        return redirect(url_for('doctor.doctor_self_availability'))

    return render_template(
        'pages/doctors/self_availability.html',
        doctor=doctor
    )



@doctor_bp.route('/appointment/<int:appointment_id>/add_treatment', methods=['GET'])
@login_required
def doctor_add_treatment(appointment_id):
    if current_user.role != 'doctor':
        return "Access Denied", 403

    appointment = Appointment.query.get_or_404(appointment_id)

    # Only the doctor assigned can edit
    if appointment.doctor_id != current_user.id:
        return "Unauthorized", 403

    # Loading existing treatment if any
    treatment = Treatment.query.filter_by(appointment_id=appointment_id).first()

    return render_template(
        'pages/doctors/add_treatment.html',
        appointment=appointment,
        treatment=treatment
    )

@doctor_bp.route('/appointment/<int:appointment_id>/save_treatment', methods=['POST'])
@login_required
def doctor_save_treatment(appointment_id):
    if current_user.role != 'doctor':
        return "Access Denied", 403

    appointment = Appointment.query.get_or_404(appointment_id)

    if appointment.doctor_id != current_user.id:
        return "Unauthorized", 403

    diagnosis = request.form.get('diagnosis')
    prescription = request.form.get('prescription')
    treatment_text = request.form.get('treatment')
    notes = request.form.get('notes')

    treatment = Treatment.query.filter_by(appointment_id=appointment_id).first()

    if not treatment:
        treatment = Treatment(
            appointment_id=appointment_id,
            diagnosis=diagnosis,
            prescription=prescription,
            treatment=treatment_text,
            notes=notes
        )
        db.session.add(treatment)
    else:
        treatment.diagnosis = diagnosis
        treatment.prescription = prescription
        treatment.treatment = treatment_text
        treatment.notes = notes

    # Mark appointment as completed when treatment is added
    appointment.status = "Completed"

    db.session.commit()
    flash("Treatment / Diagnosis saved successfully!", "success")
    return redirect(url_for('doctor.doctor_view_appointments'))


