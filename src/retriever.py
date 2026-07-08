"""
Retriever Module
"""

from langchain_core.vectorstores import VectorStoreRetriever


def get_retriever(vector_store, k: int = 4) -> VectorStoreRetriever:
    """
    Create a retriever from the FAISS vector store.
    """
    return vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": k},
    )