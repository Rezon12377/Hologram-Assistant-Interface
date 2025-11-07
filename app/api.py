import os
import requests
import logging

BYTEZ_API_KEY = os.getenv("BYTEZ_API_KEY")
BYTEZ_CHAT_API_URL = "https://api.bytez.com/models/v2/openai/v1/chat/completions"


def get_ai_response(user_input: str, history: list[dict[str, str]]) -> str:
    """Gets a response from the Bytez AI API."""
    if not BYTEZ_API_KEY:
        logging.error("BYTEZ_API_KEY not found in environment variables.")
        return "Error: API key is not configured."
    headers = {
        "Authorization": f"Bearer {BYTEZ_API_KEY}",
        "Content-Type": "application/json",
    }
    system_prompt = {
        "role": "system",
        "content": "You are AURA, a futuristic AI hologram assistant. Respond concisely and with a slightly synthetic, helpful tone.",
    }
    messages = (
        [system_prompt] + history[-4:] + [{"role": "user", "content": user_input}]
    )
    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": messages,
        "max_tokens": 150,
        "temperature": 0.7,
        "stream": False,
    }
    try:
        response = requests.post(
            BYTEZ_CHAT_API_URL, headers=headers, json=payload, timeout=20
        )
        response.raise_for_status()
        data = response.json()
        if data.get("choices") and len(data["choices"]) > 0:
            return data["choices"][0]["message"]["content"].strip()
        else:
            logging.warning(f"AI API returned empty choices. Full response: {data}")
            return "I received an empty response. Please try again."
    except requests.exceptions.HTTPError as http_err:
        logging.exception(f"HTTP error occurred: {http_err} - {response.text}")
        return f"Error communicating with AI services (HTTP {response.status_code})."
    except Exception as e:
        logging.exception(
            f"An unexpected error occurred while fetching AI response: {e}"
        )
        return "An unexpected error occurred. Please check system logs."


import base64
from elevenlabs import ElevenLabs

ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")


def text_to_speech(text: str) -> str | None:
    """Converts text to speech using ElevenLabs and returns a base64 encoded audio string."""
    if not ELEVENLABS_API_KEY:
        logging.error("ELEVENLABS_API_KEY not found in environment variables.")
        return None
    if not text.strip():
        return None
    try:
        client = ElevenLabs(api_key=ELEVENLABS_API_KEY)
        audio_generator = client.text_to_speech.convert(
            voice_id="21m00Tcm4TlvDq8ikWAM", text=text, model_id="eleven_turbo_v2_5"
        )
        audio_bytes = b"".join([chunk for chunk in audio_generator])
        return f"data:audio/mpeg;base64,{base64.b64encode(audio_bytes).decode()}"
    except Exception as e:
        logging.exception(f"Error generating speech: {e}")
        return None