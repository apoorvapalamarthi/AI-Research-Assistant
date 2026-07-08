"""
Document Summarizer
"""

from src.llm import get_llm


def summarize_document(text: str) -> str:
    llm = get_llm()

    prompt = f"""
Summarize the following document in a clear and concise way.

{text}
"""

    response = llm.invoke(prompt)

    return response.content