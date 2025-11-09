import os
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

load_dotenv(os.path.join(os.path.dirname(__file__), '../../../', '.env'))

el_client = ElevenLabs(
    api_key=os.getenv("ELEVEN_LABS_API_KEY")
)


def tts(text: str):
    audio = el_client.text_to_speech.convert(
        text=text,
        voice_id="FGY2WhTYpPnrIDTdsKH5",
        model_id="eleven_multilingual_v2",
        output_format="mp3_44100_128"
    )

    audio_bytes = b"".join(audio)
    return audio_bytes