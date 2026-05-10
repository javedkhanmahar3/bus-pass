# ============================================================
# chatbot/rule_engine.py – Rule-Based Chatbot Logic
# Handles predefined keyword → response matching
# ============================================================

import random

# ── Predefined Response Dictionary ───────────────────────────
# Each key is a keyword/phrase the user might type.
# Each value is a list of possible replies (random one is picked).

RESPONSES = {
    # Greetings
    'hello': [
        "Hello! 👋 I'm your AI assistant. How can I help you today?",
        "Hey there! Great to see you. What can I do for you?",
        "Hi! I'm here and ready to help. What's on your mind?",
    ],
    'hi': [
        "Hi there! 😊 How can I assist you today?",
        "Hello! What can I help you with?",
        "Hey! Nice to meet you. Ask me anything!",
    ],
    'hey': [
        "Hey! 👋 What's up? How can I help?",
        "Hey there! I'm listening. What do you need?",
    ],
    'good morning': [
        "Good morning! ☀️ Hope you're having a great day! How can I assist?",
        "Good morning! Ready to help you start the day right!",
    ],
    'good evening': [
        "Good evening! 🌙 How can I help you tonight?",
        "Good evening! What can I do for you?",
    ],

    # About / Services
    'services': [
        "🚀 We offer the following services:\n\n• AI-powered chatbot development\n• Web application development\n• API integration\n• Cloud deployment\n• Technical consulting\n\nWould you like to know more about any specific service?",
    ],
    'what do you do': [
        "I'm an AI chatbot that can answer your questions, provide information, and assist with various tasks. I'm powered by both rule-based logic and Google Gemini AI! 🤖",
    ],
    'about': [
        "I'm an intelligent AI chatbot built with Python Flask and Google Gemini AI. I can help you with information, answer questions, and have meaningful conversations! 💬",
    ],

    # Pricing
    'pricing': [
        "💰 Here are our pricing plans:\n\n• **Basic** – Free\n  Chat support, standard responses\n\n• **Pro** – $29/month\n  AI-powered replies, priority support\n\n• **Enterprise** – Custom pricing\n  Full integration, dedicated support\n\nInterested in a specific plan?",
    ],
    'price': [
        "Our pricing starts from **Free** for basic use! 💸 Type 'pricing' for full details.",
    ],
    'cost': [
        "Costs vary by plan. Type 'pricing' to see all available options! 📊",
    ],

    # Contact
    'contact': [
        "📬 You can reach us through:\n\n• **Email:** hello@aichatbot.com\n• **Phone:** +1 (555) 123-4567\n• **Address:** 123 AI Street, Tech City\n• **Hours:** Mon–Fri, 9AM–6PM\n\nWe typically respond within 24 hours!",
    ],
    'email': [
        "📧 Our email is: hello@aichatbot.com\nWe respond within 24 hours!",
    ],
    'phone': [
        "📞 You can call us at: +1 (555) 123-4567\nAvailable Mon–Fri, 9AM–6PM.",
    ],

    # Help
    'help': [
        "🆘 I can help you with:\n\n• **services** – What we offer\n• **pricing** – Our plans & costs\n• **contact** – How to reach us\n• **about** – About this chatbot\n• **features** – What I can do\n\nOr just ask me anything naturally — I'm powered by AI! 🤖",
    ],
    'features': [
        "✨ Here's what I can do:\n\n• Answer questions intelligently\n• Provide service & pricing info\n• AI-powered conversations via Gemini\n• Work 24/7 without breaks\n• Respond in real-time\n\nPretty cool, right? 😎",
    ],

    # Thanks
    'thanks': [
        "You're very welcome! 😊 Is there anything else I can help you with?",
        "Happy to help! Don't hesitate to ask if you need anything else. 🌟",
        "My pleasure! Feel free to come back anytime. 👋",
    ],
    'thank you': [
        "You're welcome! 🙏 It was my pleasure to assist!",
        "Anytime! That's what I'm here for. 😊",
    ],
    'thanks a lot': [
        "Aww, you're too kind! 😄 Glad I could help!",
    ],

    # Goodbye
    'bye': [
        "Goodbye! 👋 Have a wonderful day!",
        "See you later! Come back anytime you need help. 😊",
        "Bye! Take care and have a great day! 🌟",
    ],
    'goodbye': [
        "Goodbye! 🌟 It was great chatting with you!",
        "See you soon! Have an amazing day! 👋",
    ],
    'see you': [
        "See you later! 👋 Have a great one!",
    ],

    # Feelings / Small talk
    'how are you': [
        "I'm doing fantastic, thanks for asking! 😊 I'm always ready to help. How are YOU doing?",
        "Running smoothly and ready to assist! How about yourself? 🤖",
    ],
    'what is your name': [
        "I'm **Nova** 🤖 — your AI assistant! Powered by Flask and Google Gemini. Nice to meet you!",
    ],
    'who are you': [
        "I'm **Nova**, an AI chatbot built with Python Flask and Gemini AI. I'm here to help answer questions and assist you! 🚀",
    ],

    # Fun
    'joke': [
        "😄 Why do programmers prefer dark mode?\n\nBecause light attracts bugs! 🐛",
        "🤣 Why did the developer go broke?\n\nBecause he used up all his cache!",
        "😂 How many programmers does it take to change a light bulb?\n\nNone — that's a hardware problem!",
    ],
    'tell me a joke': [
        "😂 I told my computer I needed a break...\n\nNow it won't stop sending me Kit-Kat ads!",
    ],
}

# ── Default / Fallback Responses ─────────────────────────────
# Used when no keyword matches AND Gemini AI is unavailable

FALLBACK_RESPONSES = [
    "Hmm, I'm not sure about that. Could you rephrase your question? 🤔",
    "That's an interesting question! I'm still learning. Could you try asking differently?",
    "I don't have a specific answer for that right now. Try asking about our **services**, **pricing**, or **contact** info!",
    "I'm not quite sure how to answer that. Type **help** to see what I can assist with! 💡",
]


def get_rule_based_response(user_message: str) -> str | None:
    """
    Try to match the user's message against predefined rules.

    Steps:
    1. Convert message to lowercase and strip whitespace
    2. Check if any keyword is found in the message
    3. Return a random response from the matching list
    4. Return None if no match found (→ will try Gemini AI)
    """
    message = user_message.lower().strip()

    # Check each keyword against the user message
    for keyword, replies in RESPONSES.items():
        if keyword in message:
            return random.choice(replies)  # Pick a random reply

    return None  # No match found


def get_fallback_response() -> str:
    """Return a random fallback response when nothing else works."""
    return random.choice(FALLBACK_RESPONSES)
