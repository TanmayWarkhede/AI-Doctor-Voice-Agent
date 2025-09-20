import pyttsx3
import logging

logging.basicConfig(level=logging.INFO)

def speak_text(text):
    """
    Converts text to speech offline using pyttsx3
    """
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
        logging.info("Spoken the AI response.")
    except Exception as e:
        logging.error(f"TTS error: {e}")
