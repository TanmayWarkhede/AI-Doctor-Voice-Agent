from backend.audio_handler import record_audio
from backend.stt_handler import transcribe_audio
from backend.chat_handler import chat_with_ai
from backend.tts_handler import speak_text

def run_ai_doctor(audio_duration=7, test_image_path=None):
    # Step 1: Record patient voice
    audio_file = record_audio(duration=audio_duration)
    if not audio_file:
        print("Failed to record audio.")
        return
    
    # Step 2: Transcribe voice to text
    patient_text = transcribe_audio(audio_file)
    print(f"Patient said: {patient_text}")
    
    # Step 3: Chat with AI doctor
    ai_response = chat_with_ai(patient_text, image_path=test_image_path)
    print(f"AI Doctor response: {ai_response}")
    
    # Step 4: Convert AI response to speech
    speak_text(ai_response)

if __name__ == "__main__":
    # Replace with your test image if you want image analysis
    TEST_IMAGE = "assets/sample_image.jpg"
    run_ai_doctor(audio_duration=7, test_image_path=TEST_IMAGE)
