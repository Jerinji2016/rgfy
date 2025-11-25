from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from src.config import LLM_PROVIDER, OPENAI_API_KEY, OLLAMA_BASE_URL, OLLAMA_MODEL

def get_llm(temperature=0):
    """
    Returns an LLM instance based on the configuration.
    """
    if LLM_PROVIDER == "openai":
        return ChatOpenAI(
            model="gpt-3.5-turbo",
            temperature=temperature,
            api_key=OPENAI_API_KEY
        )
    elif LLM_PROVIDER == "ollama":
        return ChatOllama(
            base_url=OLLAMA_BASE_URL,
            model=OLLAMA_MODEL,
            temperature=temperature
        )
    else:
        raise ValueError(f"Unsupported LLM_PROVIDER: {LLM_PROVIDER}")
