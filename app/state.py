import reflex as rx
import asyncio
from typing import Literal, TypedDict
from app import api

AuraStatus = Literal["idle", "listening", "thinking", "speaking", "error"]


class Message(TypedDict):
    role: str
    content: str


class AuraState(rx.State):
    """Manages the state of the AURA assistant."""

    status: AuraStatus = "idle"
    user_input: str = ""
    status_history: list[str] = ["AURA Initialized. System nominal."]
    chat_history: list[Message] = []
    audio_source: str | None = None

    @rx.event
    def on_mic_click(self):
        """Handle microphone button click."""
        return rx.call_script("toggleSpeechRecognition()")

    @rx.event
    def set_status(self, new_status: AuraStatus):
        """Set the status from the frontend."""
        self.status = new_status

    @rx.event
    def add_status_history(self, message: str):
        """Add a message to the status history from the frontend."""
        self.status_history.append(message)

    @rx.event
    def process_voice_input(self, transcript: str):
        """Process the transcript from voice input."""
        if not transcript.strip():
            self.status = "idle"
            self.status_history.append("No speech detected.")
            return
        self.status = "thinking"
        self.status_history.append(f"Heard: '{transcript}'")
        self.chat_history.append({"role": "user", "content": transcript})
        return AuraState.get_response(transcript)

    @rx.event
    def handle_submit(self, form_data: dict):
        """Handle text input submission."""
        input_text = form_data["user_input"]
        if not input_text.strip():
            return
        self.user_input = ""
        self.status = "thinking"
        self.status_history.append(f"Received: '{input_text}'")
        self.chat_history.append({"role": "user", "content": input_text})
        return AuraState.get_response(input_text)

    @rx.event(background=True)
    async def get_response(self, input_text: str):
        """Fetch response from AI and update state."""
        async with self:
            self.status_history.append("Contacting neural core...")
            yield
        response_text = api.get_ai_response(input_text, self.chat_history)
        audio_data = api.text_to_speech(response_text)
        async with self:
            self.status = "speaking"
            self.status_history.append("Generating response...")
            if audio_data:
                self.audio_source = audio_data
            yield
        await asyncio.sleep(5)
        async with self:
            self.status = "idle"
            self.audio_source = None
            self.status_history.append(f"AURA: {response_text}")
            self.chat_history.append({"role": "assistant", "content": response_text})

    @rx.var
    def robot_animation_class(self) -> str:
        """Returns the CSS animation class based on the current status."""
        return f"animate-{self.status}"

    @rx.var
    def robot_glow_class(self) -> str:
        """Returns the CSS glow/color class based on the current status."""
        return f"glow-{self.status}"