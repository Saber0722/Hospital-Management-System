from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user
from ..models import Admin, Doctor, Patient
from ..extensions import db
from werkzeug.security import check_password_hash  

login_bp = Blueprint('login', __name__)

@login_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        role = request.form['role']
        username = request.form['username']
        password = request.form['password']

        admin = Admin.query.filter_by(username=username).first()
        if admin and check_password_hash(admin.password, password):
            login_user(admin)
            flash('Login successful!', 'success')
            return redirect(url_for('admin.admin_dashboard'))
        else:
                flash('Invalid username or password', 'danger')
        if role == 'doctor':
            doctor = Doctor.query.filter_by(name=username).first()
            if doctor and check_password_hash(doctor.password, password):
                login_user(doctor)
                flash('Login successful!', 'success')
                return redirect(url_for('doctor.doctor_dashboard'))
            else:
                flash('Invalid username or password', 'danger')
        elif role == 'patient':
            patient = Patient.query.filter_by(name=username).first()
            if patient and check_password_hash(patient.password, password):
                login_user(patient)
                flash('Login successful!', 'success')
                return redirect(url_for('patient.patient_dashboard'))
            else:
                flash('Invalid username or password', 'danger')
        else:
            flash('Invalid role selected', 'danger')
            return redirect(url_for('login.login'))
    return render_template('login.html')



@login_bp.route('/logout')
def logout():
    flash('You have been logged out.', 'info')
    return redirect(url_for('login.login'))
