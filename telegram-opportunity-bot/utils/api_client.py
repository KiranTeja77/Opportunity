import requests
from bot.config import BACKEND_URL


def send_message_to_backend(message):

    payload = {
        "text": message
    }

    try:
        response = requests.post(BACKEND_URL, json=payload)
        return response.json()

    except Exception as e:
        return {"error": str(e)}