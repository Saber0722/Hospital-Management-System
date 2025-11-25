from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user
from werkzeug.security import check_password_hash
from ..models import Admin, Doctor, Patient

login_bp = Blueprint('login', __name__)

@login_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        role = request.form.get('role')
        email = request.form.get('email')
        password = request.form.get('password')

        user = None

        # Lookup user by email for each role
        if role == 'admin':
            user = Admin.query.filter_by(email=email).first()  # Admin uses username field
        elif role == 'doctor':
            user = Doctor.query.filter_by(email=email).first()
        elif role == 'patient':
            user = Patient.query.filter_by(email=email).first()
        else:
            flash("Invalid role selected.", "danger")
            return redirect(url_for('login.login'))

        # Validate credentials
        if user and check_password_hash(user.password, password):
            login_user(user)
            flash(f"{role.capitalize()} login successful!", "success")

            # Redirect based on role
            if role == 'admin':
                return redirect(url_for('admin.admin_dashboard'))
            elif role == 'doctor':
                return redirect(url_for('doctor.doctor_view_appointments'))
            else:
                return redirect(url_for('patient.view_appointments'))
        else:
            flash("Invalid email or password.", "danger")

    return render_template('login.html')
    

@login_bp.route('/logout')
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for('login.login'))
