let recognition;
let isRecognizing = false;

async function triggerEvent(eventName, payload) {
    const event = new CustomEvent('reflexEvent', {
        detail: {
            name: eventName,
            payload: payload,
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
        triggerEvent('aura_state.add_status_history', 'Listening...');
    };

    recognition.onresult = (event) => {
        const transcript = event.results[event.results.length - 1][0].transcript.trim();
        console.log('Transcript:', transcript);
        triggerEvent('aura_state.process_voice_input', {transcript: transcript});
    };

    recognition.onerror = (event) => {
        console.error('Speech recognition error', event.error);
        triggerEvent('aura_state.set_status', 'error');
        triggerEvent('aura_state.add_status_history', `Speech Error: ${event.error}`);
        isRecognizing = false;
    };

    recognition.onend = () => {
        if (isRecognizing) {
            triggerEvent('aura_state.set_status', 'idle');
            triggerEvent('aura_state.add_status_history', 'Mic off. Awaiting input.');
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
