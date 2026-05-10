# ============================================================
# models/ticket.py - Ticket Model & Helper Functions
# Handles ticket data structure and database operations
# ============================================================

import uuid
from datetime import datetime
from bson import ObjectId


def generate_ticket_id():
    """Generate a unique, human-readable ticket ID like BUS-A3F2-2024."""
    short = uuid.uuid4().hex[:6].upper()
    year  = datetime.now().year
    return f"BUS-{short}-{year}"


def create_ticket(db, ticket_data):
    """
    Insert a new ticket document into MongoDB.
    Returns the inserted document with its _id.
    """
    ticket = {
        'ticket_id':        generate_ticket_id(),
        'user_id':          ticket_data['user_id'],
        'username':         ticket_data['username'],
        'passenger_name':   ticket_data['passenger_name'],
        'passenger_age':    ticket_data['passenger_age'],
        'bus_number':       ticket_data['bus_number'],
        'seat_number':      ticket_data['seat_number'],
        'from_location':    ticket_data['from_location'],
        'to_location':      ticket_data['to_location'],
        'travel_date':      ticket_data['travel_date'],
        'fare':             ticket_data['fare'],
        'booked_at':        datetime.utcnow(),
        'status':           'confirmed',
    }
    result = db.tickets.insert_one(ticket)
    ticket['_id'] = str(result.inserted_id)
    return ticket


def is_seat_taken(db, bus_number, seat_number, travel_date):
    """
    Check whether a seat is already booked on a given bus for a given date.
    Prevents duplicate bookings.
    """
    existing = db.tickets.find_one({
        'bus_number':  bus_number,
        'seat_number': int(seat_number),
        'travel_date': travel_date,
        'status':      'confirmed',
    })
    return existing is not None


def get_tickets_by_user(db, user_id):
    """Fetch all tickets belonging to a specific user, newest first."""
    tickets = list(db.tickets.find(
        {'user_id': user_id}
    ).sort('booked_at', -1))
    # Convert ObjectId to string for template use
    for t in tickets:
        t['_id'] = str(t['_id'])
    return tickets


def get_all_tickets(db):
    """Fetch all tickets (admin use), newest first."""
    tickets = list(db.tickets.find().sort('booked_at', -1))
    for t in tickets:
        t['_id'] = str(t['_id'])
    return tickets


def delete_ticket(db, ticket_id):
    """Delete a ticket by its MongoDB _id (admin use)."""
    db.tickets.delete_one({'_id': ObjectId(ticket_id)})


def get_ticket_by_id(db, ticket_id):
    """Fetch a single ticket by MongoDB _id."""
    ticket = db.tickets.find_one({'_id': ObjectId(ticket_id)})
    if ticket:
        ticket['_id'] = str(ticket['_id'])
    return ticket


# ── Bus & Route Data ────────────────────────────────────────
BUS_ROUTES = [
    {'bus_number': 'BUS-101', 'from': 'Karachi',   'to': 'Hyderabad',  'fare': 350,  'seats': 40},
    {'bus_number': 'BUS-202', 'from': 'Lahore',    'to': 'Islamabad',  'fare': 500,  'seats': 40},
    {'bus_number': 'BUS-303', 'from': 'Islamabad', 'to': 'Peshawar',   'fare': 300,  'seats': 35},
    {'bus_number': 'BUS-404', 'from': 'Multan',    'to': 'Lahore',     'fare': 400,  'seats': 45},
    {'bus_number': 'BUS-505', 'from': 'Quetta',    'to': 'Karachi',    'fare': 700,  'seats': 38},
    {'bus_number': 'BUS-606', 'from': 'Faisalabad','to': 'Rawalpindi', 'fare': 450,  'seats': 40},
]
