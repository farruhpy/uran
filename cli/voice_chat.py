import asyncio
import logging
import time

import sounddevice as sd
import soundfile as sf
import webrtcvad
import numpy as np


from uran.stt import stt
from uran.tts import generate_tts
from uran.chatbot import URANBot 
from uran.config import MESSAGES


# Logging sozlamalari
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("logs/bot.log")
    ]
)
logger = logging.getLogger(__name__)

# Vaqt monitoring loglari
timing_logger = logging.getLogger("timing")
timing_logger.setLevel(logging.INFO)
timing_file_handler = logging.FileHandler("logs/timing.log")
timing_formatter = logging.Formatter("%(asctime)s - %(message)s")
timing_file_handler.setFormatter(timing_formatter)
timing_logger.addHandler(timing_file_handler)


async def main():
    bot = URANBot()
    await bot.create_aiohttp_session()

    # Audio sozlamalar
    FORMAT = np.int16
    CHANNELS = 1
    RATE = 16000
    FRAME_DURATION = 20
    FRAME_SIZE = int(RATE * FRAME_DURATION / 1000)
    VAD_MODE = 2

    vad = webrtcvad.Vad(VAD_MODE)

    while True:
        print("\n🎤 BOT TAYYOR! Gapiring...\n")

        try:
            with sd.InputStream(samplerate=RATE, blocksize=FRAME_SIZE, channels=CHANNELS, dtype=FORMAT) as stream:
                speech_detected = False
                initial_frames = []

                while not speech_detected:
                    frame, _ = stream.read(FRAME_SIZE)
                    if vad.is_speech(frame.tobytes(), RATE):
                        speech_detected = True
                        initial_frames.append(frame)
                        print("✅ Ovoz aniqlandi.")
                        break

                frames = initial_frames
                silence_count = 0

                while True:
                    frame, _ = stream.read(FRAME_SIZE)
                    frame_bytes = frame.tobytes()
                    is_speech = vad.is_speech(frame_bytes, RATE)

                    frames.append(frame)
                    if is_speech:
                        silence_count = 0
                    else:
                        silence_count += 1
                        if silence_count > 50:
                            print("⏹️ Ovoz tugadi.")
                            break

        except Exception as e:
            print(f"🎙️ Ovoz yozishda xatolik: {e}")
            continue

        # WAV faylga yozish
        audio_data = np.concatenate(frames, axis=0)
        temp_wav_file = "temp_audio.wav"
        sf.write(temp_wav_file, audio_data, RATE)

        try:
            stt_task = asyncio.create_task(stt(bot.aiohttp_session, temp_wav_file))
            rag_task = asyncio.create_task(bot.get_rag_context("", "default_user"))

            stt_start = time.time()
            user_message = await stt_task
            stt_duration = time.time() - stt_start
            timing_logger.info(f"STT: {stt_duration:.2f} sek")

            if user_message:
                print(f"Siz: {user_message}")

                llm_start = time.time()
                rag_context = await rag_task
                response = await bot.generate_response(user_message, rag_context)
                llm_duration = time.time() - llm_start
                timing_logger.info(f"LLM: {llm_duration:.2f} sek")

                print(f"URAN: {response}")

                tts_start = time.time()
                audio_file = await generate_tts(response)
                tts_duration = time.time() - tts_start
                timing_logger.info(f"TTS: {tts_duration:.2f} sek")

                # Ovoz o‘ynatish (tanlovga ko‘ra)
                try:
                    import playsound
                    playsound.playsound(audio_file)
                except Exception as e:
                    logger.error(f"Ovozni ijro etishda xatolik: {e}")

                await bot.save_conversation(user_message, response, "default_user")
            else:
                print("❌ Ovozli xabar aniqlanmadi.")

        except Exception as e:
            print(f"Xatolik yuz berdi: {e}")

    await bot.close_aiohttp_session()


if __name__ == "__main__":
    asyncio.run(main())
