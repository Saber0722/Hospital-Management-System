from ..models import Doctor, Patient
from ..extensions import db
from flask import Blueprint, render_template, request, url_for, flash, redirect
from flask_login import current_user, login_required
from werkzeug.security import generate_password_hash

admin_bp = Blueprint('admin', __name__)

# Admins

@admin_bp.route('/admin/dashboard')
def admin_dashboard():
    return render_template('dashboards/admin.html')
# Doctors
@admin_bp.route('/admin/manage_doctors')
def admin_manage_doctors():
    return render_template('pages/admin/manage_doctors.html')

@admin_bp.route('/admin/manage_doctors/add_doctor', methods = ['GET', 'POST'])
@login_required
def admin_add_doctor():
    if not current_user.role == 'admin':
        return "Access Denied", 403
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
    return render_template('pages/admin/add_doctor.html')

# Patients

@admin_bp.route('/admin/manage_patients')
def admin_manage_patients():
    return render_template('pages/admin/manage_patients.html')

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
    return render_template('pages/admin/add_patient.html')
