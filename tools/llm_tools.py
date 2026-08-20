"""Source-grounded Gemini utilities."""
from __future__ import annotations

import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv()


def ask_gemini(prompt: str) -> str:
    """Send a prompt to Gemini and return plain text."""
    
    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GOOGLE_API_KEY was not found. Check your .env file."
        )

    model = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL", "gemini-3.6-flash"),
    google_api_key=api_key,
    )

    response = model.invoke(prompt)

    # Gemini responses are normally strings, but this safely handles
    # structured response content as well.
    if isinstance(response.content, str):
        return response.content

    return str(response.content)