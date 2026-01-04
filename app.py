import streamlit as st
import cv2
import numpy as np
import base64

st.title("Boombastic Alarm Clock")
st.header("Camera Input Example")

# Widget to capture image
picture = st.camera_input("Take a picture to stop the alarm")

# LOGIC: If no picture is captured, play a hidden looped alarm
if not picture:
    st.warning("ALARM ACTIVE! The player is hidden. Capture a photo to stop it.")
    
    # Load audio and encode to base64 for embedding
    with open("loud-emergency.mp3", "rb") as f:
        audio_bytes = f.read()
    audio_base64 = base64.b64encode(audio_bytes).decode()
    
    # HTML without the 'controls' attribute makes it hidden
    # 'autoplay' and 'loop' ensure it starts immediately and repeats
    audio_html = f"""
        <audio autoplay loop>
            <source src="data:audio/mp3;base64,{audio_base64}" type="audio/mp3">
        </audio>
    """
    st.markdown(audio_html, unsafe_allow_html=True)

else:
    # When picture is captured, the HTML block above is removed, stopping the audio
    st.success("Alarm Stopped!")
    
    # Process the captured image
    bytes_data = picture.getvalue()
    cv2_img = cv2.imdecode(np.frombuffer(bytes_data, np.uint8), cv2.IMREAD_COLOR)
    st.write(f"Captured Image Shape: {cv2_img.shape}")
    st.image(picture)
