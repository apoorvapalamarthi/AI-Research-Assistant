"""
FAISS Vector Store
"""

from pathlib import Path

from langchain_community.vectorstores import FAISS

from src.embeddings import get_embedding_model


VECTOR_DB = "data/vector_store"


def create_vector_store(documents):

    embeddings = get_embedding_model()

    db = FAISS.from_documents(
        documents,
        embeddings,
    )

    return db


def save_vector_store(db):

    Path(VECTOR_DB).mkdir(
        parents=True,
        exist_ok=True,
    )

    db.save_local(VECTOR_DB)


def load_vector_store():

    embeddings = get_embedding_model()

    return FAISS.load_local(
        VECTOR_DB,
        embeddings,
        allow_dangerous_deserialization=True,
    )