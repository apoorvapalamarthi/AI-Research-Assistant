# 🤖 AI Research Assistant using RAG

An AI-powered Research Assistant built using **Retrieval-Augmented Generation (RAG)** that enables users to upload documents and ask questions based on their content. The application uses **LangChain**, **Ollama**, **FAISS**, and **Streamlit** to provide accurate, context-aware responses.

---

## 🚀 Features

- Upload PDF, DOCX, and TXT documents
- Ask questions about uploaded documents
- AI-generated document summaries
- Key point extraction
- Quiz generation from documents
- Semantic search using FAISS
- Local LLM inference using Ollama (Llama 3.2)

---

## 🛠 Tech Stack

- Python
- Streamlit
- LangChain
- Ollama
- Llama 3.2
- nomic-embed-text
- FAISS
- PyPDF
- python-docx

---

## 📂 Project Structure

```
AI-Research-Assistant/
│
├── app.py
├── src/
├── assets/
├── prompts/
├── sample_documents/
├── tests/
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/apoorvapalamarthi/AI-Research-Assistant.git
cd AI-Research-Assistant
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Ollama

Download and install Ollama.

### 4. Download required models

```bash
ollama pull llama3.2
ollama pull nomic-embed-text
```

### 5. Run the application

```bash
streamlit run app.py
```

---

## 🔄 RAG Pipeline

1. Upload document
2. Extract text
3. Split text into chunks
4. Generate embeddings using `nomic-embed-text`
5. Store embeddings in FAISS
6. User asks a question
7. Retrieve relevant chunks
8. Generate answer using `llama3.2`
9. Display the response

---

## 🎯 Future Improvements

- Multi-document search
- Chat history memory
- Support for additional document formats
- Web search integration
- Better citation support

---

## 👨‍💻 Author

**Apoorva Palamarthi**

GitHub: https://github.com/apoorvapalamarthi
LinkedIn: https://www.linkedin.com/in/apoorva-palamarthi/