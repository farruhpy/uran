import edge_tts
import logging
from .config import Config

logger = logging.getLogger(__name__)

async def generate_tts(text: str) -> str:
    """Generate TTS audio file from text"""
    temp_file = "output.mp3"
    
    try:
        communicate = edge_tts.Communicate(
            text, 
            Config.VOICE_NAME, 
            pitch=Config.TTS_PITCH, 
            rate=Config.TTS_RATE
        )
        await communicate.save(temp_file)
        return temp_file
    except Exception as e:
        logger.error(f"Error generating TTS: {e}")
        return ""
