# ============================================================
# routes/main_routes.py - Main / Dashboard Blueprint
# ============================================================

from flask import Blueprint, render_template, current_app
from flask_login import login_required, current_user
from models.ticket import get_tickets_by_user

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    """Landing / home page."""
    return render_template('index.html')


@main_bp.route('/dashboard')
@login_required
def dashboard():
    """
    User dashboard showing:
    - Total tickets booked
    - Recent bookings
    - Quick-action cards
    """
    db      = current_app.config['DB']
    tickets = get_tickets_by_user(db, current_user.id)

    stats = {
        'total':     len(tickets),
        'confirmed': sum(1 for t in tickets if t['status'] == 'confirmed'),
    }
    # Show only the 5 most recent tickets on the dashboard
    recent_tickets = tickets[:5]

    return render_template('dashboard.html', stats=stats, recent_tickets=recent_tickets)
