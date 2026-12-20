import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

ROOT_DIR = Path(__file__).resolve().parent.parent

load_dotenv(ROOT_DIR / ".env")

MODEL = os.getenv("OPENAI_MODEL", "gpt-6-luna")

OUTPUT_DIR = ROOT_DIR / "output"


def get_client() -> OpenAI:
    """Create and return an OpenAI client."""

    api_key = os.getenv("OPENAI_API_KEY", "").strip()

    if not api_key:
        raise ValueError("OPENAI_API_KEY is missing from the .env file.")

    return OpenAI(api_key=api_key)
