import aiohttp
import speech_recognition as sr  # pip install SpeechRecognition
from .config import Config

async def stt(aiohttp_session: aiohttp.ClientSession, audio_file_path: str) -> str:
    """Google yoki Aisha asosidagi STT tanloviga ko‘ra ishlaydi"""
    if Config.STT_PROVIDER == "google":
        recognizer = sr.Recognizer()
        try:
            with sr.AudioFile(audio_file_path) as source:
                audio = recognizer.record(source)
            return recognizer.recognize_google(audio, language=Config.STT_LANGUAGE)
        except Exception as e:
            print(f"Google STT xatolik: {e}")
            return ""
    else:
        # Aisha API
        API_URL = "https://back.aisha.group/api/v1/stt/post/"
        try:
            with open(audio_file_path, 'rb') as audio_file:
                data = aiohttp.FormData()
                data.add_field('audio', audio_file, filename='live_audio.wav')
                data.add_field('title', 'live_audio')
                data.add_field('has_diarization', 'false')
                data.add_field('language', 'uz')

                async with aiohttp_session.post(API_URL,
                                        headers={"x-api-key": Config.AISHA_API_KEY},
                                        data=data,
                                        timeout=5) as response:
                    response.raise_for_status()
                    result = await response.json()
                    return result.get("transcript", "")
        except Exception as e:
            print(f"Aisha STTda xatolik: {e}")
            return ""
