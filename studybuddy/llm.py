"""Chat model setup for StudyBuddy."""
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Current models: https://console.groq.com/docs/models
DEFAULT_MODEL = "openai/gpt-oss-120b"


def get_llm(temperature: float = 0.3, model: str = DEFAULT_MODEL) -> ChatGroq:
    """Return a Groq chat model. Reads GROQ_API_KEY from .env."""
    load_dotenv()
    if not os.getenv("GROQ_API_KEY"):
        raise RuntimeError("GROQ_API_KEY is missing. Add it to your .env file.")
    return ChatGroq(model=model, temperature=temperature)