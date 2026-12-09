import streamlit as st
from elevenlabs.client import ElevenLabs

def generate_voice_alert(message):
    try:
        api_key = st.secrets["ELEVENLABS_API_KEY"]

        client = ElevenLabs(api_key=api_key)

        audio = client.text_to_speech.convert(
            text=message,
            voice_id="JBFqnCBsd6RMkjVDRZzb",
            model_id="eleven_v4",
            output_format="mp3_44100_128"
        )

        audio_bytes = b"".join(audio)

        return audio_bytes

    except Exception as e:
        st.error(f"Voice alert error: {e}")
        return None


if __name__ == "__main__":
    message = (
        "Warning! TransformerGuard AI has detected "
        "unusual transformer operating conditions. "
        "Please inspect the sensor readings."
    )

    audio_bytes = generate_voice_alert(message)

    if audio_bytes:
        with open("voice_alert.mp3", "wb") as file:
            file.write(audio_bytes)

        print("Voice alert generated successfully!")
        