"""Chat model setup for StudyBuddy."""
import os

from dotenv import load_dotenv
from langchain_core.language_models import BaseChatModel

load_dotenv()

# Current models: https://console.groq.com/docs/models
DEFAULT_MODEL = "openai/gpt-oss-120b"


def get_llm(
    temperature: float = 0.3,
    model: str | None = None,
    provider: str | None = None,
) -> BaseChatModel:
    """Return a Groq or Ollama chat model, chosen by LLM_PROVIDER in .env."""
    provider = (provider or os.getenv("LLM_PROVIDER", "groq")).strip().lower()

    if provider == "groq":
        if not os.getenv("GROQ_API_KEY"):
            raise RuntimeError("GROQ_API_KEY is missing. Add it to your .env file.")
        from langchain_groq import ChatGroq

        model = model or os.getenv("GROQ_MODEL", DEFAULT_MODEL)
        return ChatGroq(model=model, temperature=temperature)

    if provider == "ollama":
        from langchain_ollama import ChatOllama

        model = model or os.getenv("OLLAMA_MODEL", "llama3.2")
        return ChatOllama(model=model, temperature=temperature)

    raise ValueError(f"Unknown LLM_PROVIDER '{provider}'. Use 'groq' or 'ollama'.")
