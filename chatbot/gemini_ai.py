import os
import requests

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', '')

def get_gemini_response(user_message: str):
    if not GEMINI_API_KEY:
        print("[Gemini]: No API key found")
        return None

    try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={GEMINI_API_KEY}"

        payload = {
            "contents": [
                {
                    "role": "user",
                    "parts": [
                        {
                            "text": f"""You are Nova, a helpful AI assistant for BusPass Cloud, 
a bus ticketing platform. Be friendly, concise (under 120 words), 
and helpful. If asked about bus bookings, routes, or tickets, 
guide them to use the platform.

User question: {user_message}"""
                        }
                    ]
                }
            ],
            "generationConfig": {
                "temperature": 0.7,
                "maxOutputTokens": 200
            }
        }

        response = requests.post(url, json=payload, timeout=15)
        
        print(f"[Gemini Status]: {response.status_code}")
        
        if response.status_code != 200:
            print(f"[Gemini Error]: {response.text}")
            return None

        data = response.json()
        
        # Extract text safely
        candidates = data.get('candidates', [])
        if not candidates:
            print("[Gemini]: No candidates in response")
            return None
            
        content = candidates[0].get('content', {})
        parts = content.get('parts', [])
        if not parts:
            return None
            
        text = parts[0].get('text', '').strip()
        return text if text else None

    except requests.Timeout:
        print("[Gemini Error]: Request timed out")
        return None
    except Exception as e:
        print(f"[Gemini Error]: {e}")
        return None


def is_gemini_available():
    return bool(GEMINI_API_KEY)