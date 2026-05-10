# ============================================================
# routes/ticket_routes.py - Ticket / Booking Blueprint
# Handles: Book ticket, View tickets, View single ticket (QR)
# ============================================================

import qrcode
import io
import base64
from flask import (Blueprint, render_template, request,
                   redirect, url_for, flash, current_app, jsonify)
from flask_login import login_required, current_user
from models.ticket import (create_ticket, is_seat_taken,
                            get_tickets_by_user, get_ticket_by_id,
                            BUS_ROUTES)

ticket_bp = Blueprint('tickets', __name__)


# ── Helper ──────────────────────────────────────────────────
def generate_qr_base64(data: str) -> str:
    """
    Generate a QR code image from `data` and return it
    as a base64-encoded PNG string suitable for <img src="...">.
    """
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=6,
        border=2,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color='#1a1a2e', back_color='white')

    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    buffer.seek(0)
    return base64.b64encode(buffer.read()).decode('utf-8')


# ── Routes ───────────────────────────────────────────────────

@ticket_bp.route('/book', methods=['GET', 'POST'])
@login_required
def book_ticket():
    """
    GET  → show booking form with bus routes
    POST → validate, check seat availability, save ticket
    """
    if request.method == 'POST':
        db = current_app.config['DB']

        bus_number     = request.form.get('bus_number', '').strip()
        seat_number    = request.form.get('seat_number', '').strip()
        passenger_name = request.form.get('passenger_name', '').strip()
        passenger_age  = request.form.get('passenger_age', '').strip()
        travel_date    = request.form.get('travel_date', '').strip()

        # ── Validation ───────────────────────────────────────
        if not all([bus_number, seat_number, passenger_name, passenger_age, travel_date]):
            flash('All fields are required.', 'danger')
            return render_template('book_ticket.html', buses=BUS_ROUTES)

        if not seat_number.isdigit() or not passenger_age.isdigit():
            flash('Seat number and age must be numbers.', 'danger')
            return render_template('book_ticket.html', buses=BUS_ROUTES)

        # Find the chosen bus route for fare & location data
        chosen_bus = next((b for b in BUS_ROUTES if b['bus_number'] == bus_number), None)
        if not chosen_bus:
            flash('Invalid bus selected.', 'danger')
            return render_template('book_ticket.html', buses=BUS_ROUTES)

        seat_num = int(seat_number)
        if seat_num < 1 or seat_num > chosen_bus['seats']:
            flash(f'Seat must be between 1 and {chosen_bus["seats"]}.', 'danger')
            return render_template('book_ticket.html', buses=BUS_ROUTES)

        # ── Duplicate seat check ─────────────────────────────
        if is_seat_taken(db, bus_number, seat_num, travel_date):
            flash(f'Seat {seat_num} on {bus_number} is already booked for {travel_date}. '
                  'Please choose a different seat.', 'warning')
            return render_template('book_ticket.html', buses=BUS_ROUTES)

        # ── Create ticket ────────────────────────────────────
        ticket_data = {
            'user_id':        current_user.id,
            'username':       current_user.username,
            'passenger_name': passenger_name,
            'passenger_age':  int(passenger_age),
            'bus_number':     bus_number,
            'seat_number':    seat_num,
            'from_location':  chosen_bus['from'],
            'to_location':    chosen_bus['to'],
            'travel_date':    travel_date,
            'fare':           chosen_bus['fare'],
        }
        ticket = create_ticket(db, ticket_data)

        flash(f'Ticket booked successfully! Your Ticket ID: {ticket["ticket_id"]}', 'success')
        return redirect(url_for('tickets.view_ticket', ticket_id=ticket['_id']))

    return render_template('book_ticket.html', buses=BUS_ROUTES)


@ticket_bp.route('/my-tickets')
@login_required
def my_tickets():
    """Show all tickets booked by the current user."""
    db      = current_app.config['DB']
    tickets = get_tickets_by_user(db, current_user.id)
    return render_template('my_tickets.html', tickets=tickets)


@ticket_bp.route('/view/<ticket_id>')
@login_required
def view_ticket(ticket_id):
    """
    Show a single ticket with:
    - Full booking details
    - QR code (encodes the ticket_id for scanning)
    """
    db     = current_app.config['DB']
    ticket = get_ticket_by_id(db, ticket_id)

    if not ticket:
        flash('Ticket not found.', 'danger')
        return redirect(url_for('tickets.my_tickets'))

    # Only the owner (or admin) can view a ticket
    if ticket['user_id'] != current_user.id and not current_user.is_admin:
        flash('You do not have permission to view this ticket.', 'danger')
        return redirect(url_for('tickets.my_tickets'))

    # Generate QR code containing the unique ticket ID
    qr_data   = f"BUS PASS | Ticket: {ticket['ticket_id']} | Passenger: {ticket['passenger_name']} | Bus: {ticket['bus_number']} | Seat: {ticket['seat_number']} | Date: {ticket['travel_date']}"
    qr_base64 = generate_qr_base64(qr_data)

    return render_template('view_ticket.html', ticket=ticket, qr_base64=qr_base64)


@ticket_bp.route('/api/seats/<bus_number>/<travel_date>')
@login_required
def get_booked_seats(bus_number, travel_date):
    """
    AJAX endpoint – returns list of already-booked seat numbers
    for a given bus + date, so the frontend can grey them out.
    """
    db = current_app.config['DB']
    booked = db.tickets.find(
        {'bus_number': bus_number, 'travel_date': travel_date, 'status': 'confirmed'},
        {'seat_number': 1, '_id': 0}
    )
    seat_list = [doc['seat_number'] for doc in booked]
    return jsonify({'booked_seats': seat_list})
