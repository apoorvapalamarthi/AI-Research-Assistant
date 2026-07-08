"""
Key Point Extraction
"""

from src.llm import get_llm


def extract_key_points(text: str) -> str:

    llm = get_llm()

    prompt = f"""
Extract the important key points from this document.

Return the result as bullet points.

{text}
"""

    response = llm.invoke(prompt)

    return response.content