import os
from dotenv import load_dotenv

# .env faylni yuklash
load_dotenv()

class Config:
    # Azure OpenAI
    AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
    AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
    AZURE_OPENAI_DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
    AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")

    # Embedding modeli
    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")

    # TTS (text-to-speech)
    VOICE_NAME = os.getenv("VOICE_NAME")
    TTS_RATE = os.getenv("TTS_RATE", "+0%")
    TTS_PITCH = os.getenv("TTS_PITCH", "+0Hz")
    
    # STT (speech-to-text)
    AISHA_API_KEY = os.getenv("AISHA_API_KEY")
    STT_LANGUAGE = os.getenv("STT_LANGUAGE", "uz-UZ")

    # RAG fayllari
    TEXT_FILE_PATH = os.getenv("TEXT_FILE_PATH", "data/example.txt")
    CHROMA_DB_DIR = os.getenv("CHROMA_DB_DIR", "chroma_db")

    # Javob format
    CONVERSATION_MODE = os.getenv("CONVERSATION_MODE", "text")


# Prompt faylini yuklash
try:
    with open("uran/system_instruction.txt", "r", encoding="utf-8") as f:
        SYSTEM_INSTRUCTION = f.read()
except FileNotFoundError:
    SYSTEM_INSTRUCTION = ""

# Prompt template
TEMPLATE_PROMPT = """Use the context below to answer the question.

Context:
{context}

Question:
{question}

Answer:"""

# Default messages for chat initialization
MESSAGES = [
    {"role": "system", "content": SYSTEM_INSTRUCTION or "You are a helpful assistant."}
]

