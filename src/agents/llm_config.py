
import os

from dotenv import load_dotenv
from crewai import LLM

load_dotenv()


def get_crewai_llm():

    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv(
        "GEMINI_MODEL",
        "gemini-3.1-flash-lite"
    )

    if not api_key:
        raise ValueError("GEMINI_API_KEY not found.")

    return LLM(
        model=f"gemini/{model}",
        api_key=api_key,
        temperature=0.2
    )
