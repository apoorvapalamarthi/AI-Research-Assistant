"""
RAG Pipeline
"""

from src.llm import get_llm
from src.retriever import get_retriever


def build_rag_chain(vector_store):
    """
    Build a simple RAG pipeline.
    """
    return {
        "llm": get_llm(),
        "retriever": get_retriever(vector_store),
    }


def ask_question(chain, question: str):
    """
    Retrieve relevant documents and answer the question.
    """
    retriever = chain["retriever"]
    llm = chain["llm"]

    docs = retriever.invoke(question)

    context = "\n\n".join(doc.page_content for doc in docs)

    prompt = f"""
You are an AI Research Assistant.

Use ONLY the information provided below to answer the question.

If the answer is not present in the context, reply:
"I couldn't find that information in the uploaded documents."

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    return {
        "result": response.content,
        "source_documents": docs,
    }