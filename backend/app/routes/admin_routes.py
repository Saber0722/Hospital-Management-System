from ..models import Department, Doctor, Patient, Department, Appointment, Treatment
from ..extensions import db
from flask import Blueprint, render_template, request, url_for, flash, redirect
from flask_login import current_user, login_required
from werkzeug.security import generate_password_hash
from sqlalchemy import or_
from datetime import datetime


admin_bp = Blueprint('admin', __name__)

# Admins
@admin_bp.route('/admin/dashboard')
def admin_dashboard():
    return render_template('dashboards/admin.html')
# Doctors
@admin_bp.route('/admin/manage_doctors')
def admin_manage_doctors():
    return render_template('pages/admin/doctors/manage_doctors.html')


# Add Doctor
@admin_bp.route('/admin/manage_doctors/add_doctor', methods = ['GET', 'POST'])
@login_required
def admin_add_doctor():
    if not current_user.role == 'admin':
        return "Access Denied", 403
    if request.method == 'GET':
        departments = Department.query.all()
        return render_template('pages/admin/doctors/add_doctor.html', departments=departments)
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        department_id = request.form['department_id']
        role = 'doctor'
        
        if Doctor.query.filter_by(email=email).first():
            flash('Email already exists!', 'danger')
            return redirect(url_for('admin.admin_add_doctor'))

        try:
            new_doctor = Doctor(name=name, email=email, password=generate_password_hash(password), department_id=department_id, role=role)
            db.session.add(new_doctor)
            db.session.commit()
            flash('Doctor added successfully!', 'success')
            return redirect(url_for('admin.admin_manage_doctors'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding doctor: {str(e)}', 'danger')
            return redirect(url_for('admin.admin_add_doctor'))

# View Doctors
@admin_bp.route('/admin/manage_doctors/view_doctors', methods=['GET'])
@login_required
def admin_view_doctors():
    if current_user.role != 'admin':
        return "Access Denied", 403
    search = request.args.get('search', '').strip()
    query = Doctor.query.join(Department)
    if search:
        if search.isdigit():
            query = query.filter(
                or_(
                    Doctor.id == int(search),
                    Doctor.department_id == int(search),
                    Doctor.name.ilike(f"%{search}%"),
                    Department.name.ilike(f"%{search}%")
                )
            )
        else:
            query = query.filter(
                or_(
                    Doctor.name.ilike(f"%{search}%"),
                    Department.name.ilike(f"%{search}%")
                )
            )
    doctors = query.all()
    return render_template('pages/admin/doctors/view_doctors.html', doctors=doctors, search=search)


# Edit Doctor
@admin_bp.route('/admin/manage_doctors/edit_doctor/<int:doctor_id>', methods = ['GET', 'POST'])
@login_required
def admin_edit_doctor(doctor_id):
    if not current_user.role == 'admin':
        return "Access Denied", 403
    doctor = Doctor.query.get_or_404(doctor_id)
    if request.method == 'POST':
        doctor.name = request.form['name']
        doctor.email = request.form['email']
        doctor.department_id = request.form['department_id']
        doctor.is_blacklisted = 'is_blacklisted' in request.form
        try:
            db.session.commit()
            flash('Doctor updated successfully!', 'success')
            return redirect(url_for('admin.admin_view_doctors'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating doctor: {str(e)}', 'failed')
            return redirect(url_for('admin.admin_edit_doctor', doctor_id=doctor_id))
    return render_template('pages/admin/doctors/edit_doctor.html', doctor=doctor, departments=Department.query.all())

# Delete Doctor
@admin_bp.route('/admin/manage_doctors/delete_doctor/<int:doctor_id>', methods=['POST','DELETE'])
@login_required
def admin_delete_doctor(doctor_id):
    if not current_user.role == 'admin':
        return "Access Denied", 403
    doctor = Doctor.query.get_or_404(doctor_id)
    try:
        db.session.delete(doctor)
        db.session.commit()
        flash('Doctor deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting doctor: {str(e)}', 'failed')
    return redirect(url_for('admin.admin_manage_doctors'))

# Patients

@admin_bp.route('/admin/manage_patients')
def admin_manage_patients():
    return render_template('pages/admin/patients/manage_patients.html')

# Add Patients
@admin_bp.route('/admin/manage_patients/add_patient', methods = ['GET', 'POST'])
@login_required
def admin_add_patient():
    if not current_user.role == 'admin':
        return "Access Denied", 403
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        role = 'patient'

        if Patient.query.filter_by(email=email).first():
            flash('Email already exists!', 'danger')
            return redirect(url_for('admin.admin_add_patient'))

        try:
            new_patient = Patient(name=name, email=email, password=generate_password_hash(password), role=role)
            db.session.add(new_patient)
            db.session.commit()
            flash('Patient added successfully!', 'success')
            return redirect(url_for('admin.admin_manage_patients'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding patient: {str(e)}', 'danger')
            return redirect(url_for('admin.admin_add_patient'))
    return render_template('pages/admin/patients/add_patient.html')

# View Patients
@admin_bp.route('/admin/manage_patients/view_patients')
@login_required
def admin_view_patients():
    if not current_user.role == 'admin':
        return "Access Denied", 403

    query = request.args.get('query', '').strip()
    
    if query:
        patients = Patient.query.filter(
            (Patient.name.ilike(f"%{query}%")) |
            (Patient.email.ilike(f"%{query}%")) |
            (Patient.id.cast(db.String).ilike(f"%{query}%"))
        ).all()
    else:
        patients = Patient.query.all()

    return render_template(
        'pages/admin/patients/view_patients.html',
        patients=patients,
        query=query
    )

# Edit Patients
@admin_bp.route('/admin/manage_patients/edit_patient/<int:patient_id>', methods = ['GET', 'POST'])
@login_required
def admin_edit_patient(patient_id):
    if not current_user.role == 'admin':
        return "Access Denied", 403
    patient = Patient.query.get_or_404(patient_id)
    if request.method == 'POST':
        patient.name = request.form['name']
        patient.email = request.form['email']
        patient.phone = request.form['phone']
        patient.doctor_id = int(request.form['doctor_id']) if request.form['doctor_id'] else None
        patient.medical_history = request.form['medical_history']
        is_blacklisted_str = request.form.get('is_blacklisted', 'False')
        patient.is_blacklisted = True if is_blacklisted_str.lower() == 'true' else False
        try:
            db.session.commit()
            flash('Patient updated successfully!', 'success')
            return redirect(url_for('admin.admin_view_patients'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating patient: {str(e)}', 'failed')
            return redirect(url_for('admin.admin_edit_patient', patient_id=patient_id))
    return render_template('pages/admin/patients/edit_patient.html', patient=patient)

# Delete Patients
@admin_bp.route('/admin/manage_patients/delete_patient/<int:patient_id>', methods=['POST','DELETE'])
@login_required
def admin_delete_patient(patient_id):
    if not current_user.role == 'admin':
        return "Access Denied", 403
    patient = Patient.query.get_or_404(patient_id)
    try:
        db.session.delete(patient)
        db.session.commit()
        flash('Patient deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting patient: {str(e)}', 'failed')
    return redirect(url_for('admin.admin_manage_patients'))



# Departments
@admin_bp.route('/admin/manage_departments')
def admin_manage_departments():
    return render_template('pages/admin/departments/manage_departments.html')

# Add Departments
@admin_bp.route('/admin/manage_departments/add_department', methods = ['GET', 'POST'])
@login_required
def admin_add_department():
    if not current_user.role == 'admin':
        return "Access Denied", 403
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']

        try:
            new_department = Department(name=name, description=description)
            db.session.add(new_department)
            db.session.commit()
            flash('Department added successfully!', 'success')
            return redirect(url_for('admin.admin_manage_departments'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding department: {str(e)}', 'danger')
            return redirect(url_for('admin.admin_add_department'))
    return render_template('pages/admin/departments/add_department.html')

# View Departments
@admin_bp.route('/admin/manage_departments/view_departments')
@login_required
def admin_view_departments():
    if not current_user.role == 'admin':
        return "Access Denied", 403
    departments = Department.query.all()
    return render_template('pages/admin/departments/view_departments.html', departments=departments)

# Edit departments
@admin_bp.route('/admin/manage_departments/edit_department/<int:department_id>', methods = ['GET', 'POST'])
@login_required
def admin_edit_department(department_id):
    if not current_user.role == 'admin':
        return "Access Denied", 403
    department = Department.query.get_or_404(department_id)
    if request.method == 'POST':
        department.name = request.form['name']
        department.description = request.form['description']
        try:
            db.session.commit()
            flash('Department updated successfully!', 'success')
            return redirect(url_for('admin.admin_view_departments'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating department: {str(e)}', 'failed')
            return redirect(url_for('admin.admin_edit_department', department_id=department_id))
    return render_template('pages/admin/departments/edit_department.html', department=department)

# Delete departments
@admin_bp.route('/admin/manage_departments/delete_department/<int:department_id>', methods=['POST','DELETE'])
@login_required
def admin_delete_department(department_id):
    if not current_user.role == 'admin':
        return "Access Denied", 403
    department = Department.query.get_or_404(department_id)
    try:
        db.session.delete(department)
        db.session.commit()
        flash('Department deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting department: {str(e)}', 'failed')
    return redirect(url_for('admin.admin_view_departments'))

# Appointments
# Manage Appointments
@admin_bp.route('/admin/manage_appointments')
@login_required
def admin_manage_appointments():
    if not current_user.role == 'admin':
        return "Access Denied", 403
    return render_template('pages/admin/appointments/manage_appointments.html')

# View Appointments
@admin_bp.route('/admin/manage_appointments/view_appointments')
@login_required
def admin_view_appointments():
    if not current_user.role == 'admin':
        return "Access Denied", 403
    appointments = (
    db.session.query(
        Appointment.id,
        Patient.name.label('patient_name'),
        Doctor.name.label('doctor_name'),
        Appointment.date,
        Appointment.time,
        Appointment.status
    )
    .select_from(Appointment)
    .join(Patient, Patient.id == Appointment.patient_id)
    .join(Doctor, Doctor.id == Appointment.doctor_id)
    .all()
    )
    return render_template('pages/admin/appointments/view_appointments.html', appointments=appointments)

# Add Appointments
@admin_bp.route('/admin/manage_appointments/add_appointments', methods = ['GET', 'POST'])
@login_required
def admin_add_appointment():
    if not current_user.role == 'admin':
        return "Access Denied", 403
    if request.method == 'POST':
        patient_id = request.form['patient_id']
        doctor_id = request.form['doctor_id']
        date = request.form['date']
        time = request.form['time']
        status = request.form['status']
        date = datetime.strptime(request.form['date'], "%Y-%m-%d").date()
        time = datetime.strptime(request.form['time'], "%H:%M").time()
        try:
            new_appointment = Appointment(patient_id=patient_id, doctor_id=doctor_id, date=date, time=time, status=status)
            db.session.add(new_appointment)
            db.session.commit()
            flash('Appointment added successfully!', 'success')
            return redirect(url_for('admin.admin_view_appointments'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding appointment: {str(e)}', 'danger')
            return redirect(url_for('admin.admin_add_appointment'))
    patients = Patient.query.all()
    doctors = Doctor.query.all()
    return render_template('pages/admin/appointments/add_appointments.html', patients=patients, doctors=doctors)

# Edit Appointments
@admin_bp.route('/admin/manage_appointments/edit_appointment/<int:appointment_id>', methods=['GET', 'POST'])
@login_required
def admin_edit_appointment(appointment_id):
    if current_user.role != 'admin':
        return "Access Denied", 403
    appointment = Appointment.query.get_or_404(appointment_id)
    patients = Patient.query.all()
    doctors = Doctor.query.all()
    if request.method == 'POST':
        appointment.patient_id = request.form['patient_id']
        appointment.doctor_id = request.form['doctor_id']
        appointment.date = datetime.strptime(request.form['date'], "%Y-%m-%d").date()
        appointment.time = datetime.strptime(request.form['time'], "%H:%M").time()
        appointment.status = request.form['status']
        try:
            db.session.commit()
            flash('Appointment updated successfully!', 'success')
            return redirect(url_for('admin.admin_view_appointments'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating appointment: {str(e)}', 'danger')
            return redirect(url_for('admin.admin_edit_appointment', appointment_id=appointment_id))
    return render_template(
        'pages/admin/appointments/edit_appointment.html',
        appointment=appointment,
        patients=patients,
        doctors=doctors
    )


# Delete Appointments
@admin_bp.route('/admin/manage_appointments/delete_appointment/<int:appointment_id>', methods=['POST'])
@login_required
def admin_delete_appointment(appointment_id):
    if current_user.role != 'admin':
        return "Access Denied", 403

    appointment = Appointment.query.get_or_404(appointment_id)
    try:
        db.session.delete(appointment)
        db.session.commit()
        flash('Appointment deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting appointment: {str(e)}', 'danger')

    return redirect(url_for('admin.admin_view_appointments'))