import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), '../../../', '.env'))

groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def stt(filename: str) -> str:
    with open(filename, "rb") as audio_file:
        transcription = groq_client.audio.transcriptions.create(
            file=(filename, audio_file.read()),
            model="whisper-large-v3-turbo",
            prompt="Specify context or spelling",
            response_format="json",
            language="es",
            temperature=0.1
        )
    
    return transcription.text
