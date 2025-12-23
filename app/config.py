import os
from dotenv import load_dotenv

# Force load from project root
load_dotenv(dotenv_path=".env", override=True)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

CHROMA_PERSIST_DIR = "chroma_db"
DOCS_PATH = "data/documents"

if not OPENAI_API_KEY:
    raise RuntimeError("OPENAI_API_KEY not loaded from .env")

if not WEATHER_API_KEY:
    raise RuntimeError("WEATHER_API_KEY not loaded from .env")
