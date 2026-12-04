from pathlib import Path
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq


PROJECT_ROOT = Path(__file__).resolve().parents[2]
ENV_PATH = PROJECT_ROOT / ".env"

load_dotenv(ENV_PATH)

GROQ_MODEL = os.getenv("GROQ_MODEL")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing from environment")

if not GROQ_MODEL:
    raise ValueError("GROQ_MODEL is missing from environment")

llm = ChatGroq(
    model=GROQ_MODEL,
    api_key=GROQ_API_KEY,
)