from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user
from werkzeug.security import check_password_hash
from ..models import Admin, Doctor, Patient

login_bp = Blueprint('login', __name__)

@login_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        role = request.form.get('role')
        username = request.form.get('username')
        password = request.form.get('password')

        user = None
        # Match the correct field per role
        if role == 'admin':
            user = Admin.query.filter_by(username=username).first()
        elif role == 'doctor':
            user = Doctor.query.filter_by(name=username).first()
        elif role == 'patient':
            user = Patient.query.filter_by(name=username).first()
        else:
            flash("Invalid role selected.", "danger")
            return redirect(url_for('login.login'))

        if user and check_password_hash(user.password, password):
            print(f"✅ Login successful for: {user.role}, ID={user.id}")
            login_user(user)
            print(f"🔐 Flask-Login current_user after login: {user.role}-{user.id}")
            flash(f"{role.capitalize()} login successful!", "success")


            # Redirect based on role
            if role == 'admin':
                return redirect(url_for('admin.admin_dashboard'))
            elif role == 'doctor':
                return redirect(url_for('doctor.doctor_dashboard'))
            else:
                return redirect(url_for('patient.patient_dashboard'))
        else:
            flash("Invalid credentials.", "danger")

    return render_template('login.html')


@login_bp.route('/logout')
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login.login'))
