# routes/chatbot_routes.py
from flask import Blueprint, request, jsonify
from chatbot.rule_engine import get_rule_based_response, get_fallback_response
from chatbot.gemini_ai import get_gemini_response

chatbot_bp = Blueprint('chatbot', __name__)

@chatbot_bp.route('/api/chat', methods=['POST'])
def chat():
    data = request.get_json()
    if not data or 'message' not in data:
        return jsonify({'reply': 'Please send a message!'}), 400

    user_message = data['message'].strip()
    if not user_message:
        return jsonify({'reply': 'Please type something! 😊'})

    # Add bus-pass specific rules first
    reply = get_bus_response(user_message)
    if reply:
        return jsonify({'reply': reply})

    # Then try general rules
    reply = get_rule_based_response(user_message)
    if reply:
        return jsonify({'reply': reply})

    # Then try Gemini AI
    reply = get_gemini_response(user_message)
    if reply:
        return jsonify({'reply': reply})

    return jsonify({'reply': get_fallback_response()})


def get_bus_response(message):
    """Bus Pass specific responses."""
    message = message.lower()
    
    bus_rules = {
        'book': '🎫 To book a ticket:\n1. Login to your account\n2. Click "Book Ticket"\n3. Select bus & seat\n4. Enter passenger details\n5. Confirm booking!\n\nNeed help? Ask me anything!',
        'ticket': '🎫 You can book, view, and download your tickets from the dashboard. Each ticket has a unique QR code for verification!',
        'seat': '💺 Our seat map shows available (green) and booked (red) seats in real-time. Just click your preferred seat!',
        'qr': '📱 Every ticket gets a unique QR code you can print or show on your phone for boarding.',
        'bus': '🚌 We have 6 routes available:\n• BUS-101: Karachi → Hyderabad\n• BUS-202: Lahore → Islamabad\n• BUS-303: Islamabad → Peshawar\n• BUS-404: Multan → Lahore\n• BUS-505: Quetta → Karachi\n• BUS-606: Faisalabad → Rawalpindi',
        'route': '🗺️ Type "bus" to see all available routes and fares!',
        'fare': '💰 Fares range from ₨300 to ₨700 depending on route. Type "bus" to see all routes with prices!',
        'price': '💰 Fares range from ₨300 to ₨700. Type "bus" to see all routes with prices!',
        'cancel': '❌ To cancel a booking, please contact our support team or visit the admin panel.',
        'login': '🔐 Click "Login" in the navbar, enter your email and password to access your account.',
        'register': '📝 Click "Register Free" to create a new account. It\'s completely free!',
        'account': '👤 You can manage your account from the dashboard after logging in.',
        'dashboard': '📊 Your dashboard shows all your bookings, stats, and quick actions after login.',
        'admin': '🛡️ Admin panel is accessible to administrators only at /admin after login.',
        'how to book': '🎫 Booking is easy!\n1. Register/Login\n2. Click Book Ticket\n3. Choose your route\n4. Pick a seat\n5. Enter details\n6. Get your QR ticket!',
    }
    
    for keyword, response in bus_rules.items():
        if keyword in message:
            return response
    
    return None