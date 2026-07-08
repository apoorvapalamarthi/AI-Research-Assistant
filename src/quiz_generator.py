"""
Quiz Generator
"""

from src.llm import get_llm


def generate_quiz(text: str, questions: int = 5):

    llm = get_llm()

    prompt = f"""
Generate {questions} quiz questions with answers from this document.

{text}
"""

    response = llm.invoke(prompt)

    return response.content