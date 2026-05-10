# ============================================================
# routes/auth_routes.py - Authentication Blueprint
# Handles: Register, Login, Logout
# ============================================================

from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from models.user import User

# Create blueprint named 'auth'
auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """
    GET  → show registration form
    POST → validate input, hash password, save user to MongoDB
    """
    # If user is already logged in, redirect to dashboard
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))

    if request.method == 'POST':
        db       = current_app.config['DB']
        username = request.form.get('username', '').strip()
        email    = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        confirm  = request.form.get('confirm_password', '')

        # ── Validation ──────────────────────────────────────
        if not all([username, email, password, confirm]):
            flash('All fields are required.', 'danger')
            return render_template('register.html')

        if len(username) < 3:
            flash('Username must be at least 3 characters.', 'danger')
            return render_template('register.html')

        if password != confirm:
            flash('Passwords do not match.', 'danger')
            return render_template('register.html')

        if len(password) < 6:
            flash('Password must be at least 6 characters.', 'danger')
            return render_template('register.html')

        # ── Check for duplicate username / email ─────────────
        if db.users.find_one({'username': username}):
            flash('Username already taken. Please choose another.', 'danger')
            return render_template('register.html')

        if db.users.find_one({'email': email}):
            flash('Email already registered. Please log in.', 'danger')
            return render_template('register.html')

        # ── Hash password & insert user ──────────────────────
        hashed_pw = generate_password_hash(password)
        user_doc  = {
            'username': username,
            'email':    email,
            'password': hashed_pw,
            'is_admin': False,
        }
        db.users.insert_one(user_doc)

        flash('Account created successfully! Please log in.', 'success')
        return redirect(url_for('auth.login'))

    return render_template('register.html')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """
    GET  → show login form
    POST → verify credentials, create Flask-Login session
    """
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))

    if request.method == 'POST':
        db       = current_app.config['DB']
        email    = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        if not email or not password:
            flash('Email and password are required.', 'danger')
            return render_template('login.html')

        # Find user by email
        user_doc = db.users.find_one({'email': email})

        if user_doc and check_password_hash(user_doc['password'], password):
            user = User(user_doc)
            login_user(user)  # Creates the secure session cookie
            flash(f'Welcome back, {user.username}!', 'success')

            # Redirect to the page the user was trying to visit, or dashboard
            next_page = request.args.get('next')
            return redirect(next_page or url_for('main.dashboard'))
        else:
            flash('Invalid email or password. Please try again.', 'danger')

    return render_template('login.html')


@auth_bp.route('/logout')
@login_required
def logout():
    """Log out the current user and clear their session."""
    logout_user()
    flash('You have been logged out successfully.', 'info')
    return redirect(url_for('auth.login'))
