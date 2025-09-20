import streamlit as st
from backend.audio_handler import record_audio
from backend.stt_handler import transcribe_audio
from backend.chat_handler import chat_with_ai
from backend.tts_handler import speak_text
import time

st.set_page_config(page_title="AI Doctor Voice Agent", page_icon="🩺")

st.title("🩺 AI Doctor Voice Agent")
st.markdown("Upload an image (optional), record your voice, and get AI-assisted health advice.")

# Step 1: Optional image upload
image_file = st.file_uploader("Upload image (optional)", type=["jpg","jpeg","png"])
image_path = None
if image_file:
    image_path = f"temp_{int(time.time())}.jpg"
    with open(image_path, "wb") as f:
        f.write(image_file.getbuffer())
    st.success("Image uploaded successfully!")

# Step 2: Audio recording
duration = st.slider("Recording Duration (seconds)", min_value=3, max_value=15, value=7)
record_btn = st.button("🎤 Record Voice")

if record_btn:
    st.info("Recording audio...")
    audio_file = record_audio(duration=duration)
    
    if audio_file:
        st.success(f"Audio recorded: {audio_file}")
        
        # Step 3: Transcribe audio
        with st.spinner("Transcribing audio..."):
            patient_text = transcribe_audio(audio_file)
            st.write(f"**You said:** {patient_text}")
        
        # Step 4: Chat with AI Doctor
        with st.spinner("AI Doctor is analyzing..."):
            ai_response = chat_with_ai(patient_text, image_path=image_path)
            st.write(f"**AI Doctor:** {ai_response}")
            
            # Step 5: Speak AI response
            speak_text(ai_response)
    else:
        st.error("Failed to record audio. Try again.")
