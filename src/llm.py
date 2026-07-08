"""
LLM Module
"""

from langchain_ollama import ChatOllama


OLLAMA_URL = "http://localhost:11434"
MODEL_NAME = "llama3.2"


def get_llm():
    """
    Return the local Ollama chat model.
    """
    return ChatOllama(
        model=MODEL_NAME,
        base_url=OLLAMA_URL,
        temperature=0,
    )