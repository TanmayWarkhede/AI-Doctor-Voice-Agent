import sounddevice as sd
import soundfile as sf
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def record_audio(filename="patient.wav", duration=5, fs=44100):
    """
    Records audio from microphone and saves as WAV.
    """
    try:
        logging.info("Recording audio...")
        audio = sd.rec(int(duration * fs), samplerate=fs, channels=1)
        sd.wait()
        sf.write(filename, audio, fs)
        logging.info(f"Audio saved to {filename}")
        return filename
    except Exception as e:
        logging.error(f"Error recording audio: {e}")
        return None
