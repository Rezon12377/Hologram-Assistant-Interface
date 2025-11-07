import reflex as rx

jscode = """
let recognition;
let isRecognizing = false;

async function triggerEvent(eventName, transcript) {
    const event = new CustomEvent('reflexEvent', {
        detail: {
            name: eventName,
            payload: transcript,
        },
    });
    document.dispatchEvent(event);
}

function setupSpeechRecognition() {
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SpeechRecognition) {
        console.error("Speech Recognition API not supported in this browser.");
        return;
    }

    recognition = new SpeechRecognition();
    recognition.continuous = false;
    recognition.interimResults = false;
    recognition.lang = 'en-US';

    recognition.onstart = () => {
        isRecognizing = true;
        triggerEvent('aura_state.set_status', 'listening');
        triggerEvent('aura_state.status_history.append', 'Listening...');
    };

    recognition.onresult = (event) => {
        const transcript = event.results[event.results.length - 1][0].transcript.trim();
        console.log('Transcript:', transcript);
        triggerEvent('aura_state.process_voice_input', transcript);
    };

    recognition.onerror = (event) => {
        console.error('Speech recognition error', event.error);
        triggerEvent('aura_state.set_status', 'error');
        triggerEvent('aura_state.status_history.append', `Speech Error: ${event.error}`);
        isRecognizing = false;
    };

    recognition.onend = () => {
        if (isRecognizing) {
            // If it ends but we didn't manually stop it, maybe just idle it.
            triggerEvent('aura_state.set_status', 'idle');
            triggerEvent('aura_state.status_history.append', 'Mic-off. Awaiting input.');
        }
        isRecognizing = false;
    };
}

function toggleSpeechRecognition() {
    if (!recognition) setupSpeechRecognition();
    if (isRecognizing) {
        recognition.stop();
    } else {
        try {
            recognition.start();
        } catch (e) {
            console.error("Could not start recognition: ", e);
        }
    }
}

// Initial setup
if (typeof window !== 'undefined') {
    setupSpeechRecognition();
}
"""