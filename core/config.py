import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "your_api_key_here")
    MODEL_NAME = "gemini-1.5-flash"  # Use 1.5 as it has better tool calling support
    WAKE_WORD = "jarvis"
    DATABASE_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "memory", "jarvis_memory.db")
    AUDIO_THRESHOLD = 500

config = Config()
