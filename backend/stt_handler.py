from groq import Groq
from backend.config import GROQ_API_KEY

def transcribe_audio(audio_filepath):
    client = Groq(api_key=GROQ_API_KEY)
    with open(audio_filepath, "rb") as f:
        transcription = client.audio.transcriptions.create(
            model="whisper-large-v3",
            file=f,
            language="en"
        )
    return transcription.text
