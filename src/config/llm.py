
from pathlib import Path
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from src.config.rate_limiter import llm_rate_limiter


PROJECT_ROOT = Path(__file__).resolve().parents[2]
ENV_PATH = PROJECT_ROOT / ".env"

load_dotenv(ENV_PATH)


GROQ_MODEL = os.getenv("GROQ_MODEL")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing from environment")

if not GROQ_MODEL:
    raise ValueError("GROQ_MODEL is missing from environment")


analytical_llm = ChatGroq(
    model=GROQ_MODEL,
    api_key=GROQ_API_KEY,
    temperature=float(os.getenv("ANALYTICAL_TEMPERATURE", "0.1")),
    max_tokens=int(os.getenv("ANALYTICAL_MAX_TOKENS", "2000")),
    rate_limiter=llm_rate_limiter,
    max_retries=0,
    model_kwargs={
        "top_p": float(os.getenv("ANALYTICAL_TOP_P", "0.9"))
    },
)


creative_llm = ChatGroq(
    model=GROQ_MODEL,
    api_key=GROQ_API_KEY,
    temperature=float(os.getenv("CREATIVE_TEMPERATURE", "0.7")),
    max_tokens=int(os.getenv("CREATIVE_MAX_TOKENS", "3000")),
    rate_limiter=llm_rate_limiter,
    max_retries=0,
    model_kwargs={
        "top_p": float(os.getenv("CREATIVE_TOP_P", "0.9"))
    },
)
