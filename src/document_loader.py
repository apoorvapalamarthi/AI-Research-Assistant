"""
Document Loader Module

Loads PDF, DOCX, and TXT files and converts them into LangChain
Document objects for the RAG pipeline.
"""

from pathlib import Path
from typing import List

from langchain_core.documents import Document
from pypdf import PdfReader
from docx import Document as DocxDocument


def load_pdf(file_path: Path) -> str:
    """Extract text from a PDF file."""
    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text.strip()


def load_docx(file_path: Path) -> str:
    """Extract text from a DOCX file."""
    document = DocxDocument(file_path)

    paragraphs = [
        paragraph.text
        for paragraph in document.paragraphs
        if paragraph.text.strip()
    ]

    return "\n".join(paragraphs)


def load_txt(file_path: Path) -> str:
    """Read a TXT file."""
    return file_path.read_text(encoding="utf-8")


def load_document(file_path: str) -> Document:
    """
    Load a single document and return a LangChain Document.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"{file_path} not found.")

    suffix = path.suffix.lower()

    if suffix == ".pdf":
        text = load_pdf(path)

    elif suffix == ".docx":
        text = load_docx(path)

    elif suffix == ".txt":
        text = load_txt(path)

    else:
        raise ValueError(f"Unsupported file type: {suffix}")

    return Document(
        page_content=text,
        metadata={
            "source": path.name,
            "path": str(path),
        },
    )


def load_documents(file_paths: List[str]) -> List[Document]:
    """
    Load multiple documents.
    """
    return [load_document(file_path) for file_path in file_paths]