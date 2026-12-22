
"""
Create the LLM used by the personal assistant.

Loads environment variables and initializes the Gemini chat model.
"""

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


def get_llm() -> ChatGoogleGenerativeAI:
    """
    Create a Gemini chat model.

    Raises:
        ValueError: If API key or model name is missing.
    """

    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    model = os.getenv("GEMINI_MODEL", "").strip()

    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing from .env file")

    if not model:
        raise ValueError("GEMINI_MODEL is missing from .env file")

    return ChatGoogleGenerativeAI(
        model=model,
        google_api_key=api_key,
        temperature=0,
    )
