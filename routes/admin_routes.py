# ============================================================
# routes/admin_routes.py - Admin Blueprint
# Admin-only: view all bookings, delete bookings, dashboard
# ============================================================

from functools import wraps
from flask import (Blueprint, render_template, redirect,
                   url_for, flash, current_app, request)
from flask_login import login_required, current_user
from models.ticket import get_all_tickets, delete_ticket

admin_bp = Blueprint('admin', __name__)


# ── Admin-only decorator ─────────────────────────────────────
def admin_required(f):
    """
    Custom decorator that ensures the user is both logged in
    AND has is_admin == True. Redirects non-admins to dashboard.
    """
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated:
            return redirect(url_for('auth.login'))
        if not current_user.is_admin:
            flash('Admin access required.', 'danger')
            return redirect(url_for('main.dashboard'))
        return f(*args, **kwargs)
    return decorated


# ── Admin Dashboard ──────────────────────────────────────────
@admin_bp.route('/')
@login_required
@admin_required
def admin_dashboard():
    """
    Admin overview page with:
    - Total bookings, total users
    - All booking records in a table
    """
    db      = current_app.config['DB']
    tickets = get_all_tickets(db)

    stats = {
        'total_tickets': len(tickets),
        'total_users':   db.users.count_documents({}),
        'confirmed':     sum(1 for t in tickets if t['status'] == 'confirmed'),
    }

    return render_template('admin_dashboard.html', tickets=tickets, stats=stats)


# ── Delete a Booking ─────────────────────────────────────────
@admin_bp.route('/delete/<ticket_id>', methods=['POST'])
@login_required
@admin_required
def delete_booking(ticket_id):
    """Delete a ticket by its MongoDB _id."""
    db = current_app.config['DB']
    delete_ticket(db, ticket_id)
    flash('Booking deleted successfully.', 'success')
    return redirect(url_for('admin.admin_dashboard'))


# ── Create Admin Account ─────────────────────────────────────
@admin_bp.route('/setup', methods=['GET', 'POST'])
def setup_admin():
    """
    One-time admin setup route.
    Creates an admin user if none exists.
    REMOVE or protect this route in production!
    """
    db = current_app.config['DB']

    # Block if an admin already exists
    if db.users.find_one({'is_admin': True}):
        flash('An admin account already exists.', 'info')
        return redirect(url_for('auth.login'))

    if request.method == 'POST':
        from werkzeug.security import generate_password_hash
        username = request.form.get('username', 'admin').strip()
        email    = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        if not all([username, email, password]):
            flash('All fields required.', 'danger')
            return render_template('admin_setup.html')

        hashed_pw = generate_password_hash(password)
        db.users.insert_one({
            'username': username,
            'email':    email,
            'password': hashed_pw,
            'is_admin': True,
        })
        flash('Admin account created! Please log in.', 'success')
        return redirect(url_for('auth.login'))

    return render_template('admin_setup.html')
