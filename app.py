import streamlit as st

from src.utils import create_directories, save_uploaded_file
from src.chat_history import (
    initialize_chat,
    add_message,
    get_chat,
)

from src.document_loader import load_documents
from src.text_splitter import split_documents
from src.vector_store import (
    create_vector_store,
)
from src.rag_pipeline import (
    build_rag_chain,
    ask_question,
)
from src.summarizer import summarize_document
from src.keypoints import extract_key_points
from src.quiz_generator import generate_quiz


st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🤖",
    layout="wide",
)

create_directories()
initialize_chat()

st.title("🤖 AI Research Assistant using RAG")

uploaded_files = st.file_uploader(
    "Upload PDF, DOCX or TXT files",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True,
)

if uploaded_files:

    saved_files = []

    for file in uploaded_files:
        saved_files.append(save_uploaded_file(file))

    documents = load_documents(saved_files)

    chunks = split_documents(documents)

    vector_store = create_vector_store(chunks)

    rag_chain = build_rag_chain(vector_store)

    st.success("Documents processed successfully.")

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "Ask Question",
            "Summary",
            "Key Points",
            "Quiz",
        ]
    )

    with tab1:

        question = st.text_input(
            "Ask a question about the uploaded documents"
        )

        if st.button("Submit Question"):

            result = ask_question(
                rag_chain,
                question,
            )

            add_message("User", question)
            add_message(
                "Assistant",
                result["result"],
            )

            st.subheader("Answer")

            st.write(result["result"])

            st.subheader("Source Documents")

            for doc in result["source_documents"]:
                st.write(
                    doc.metadata.get(
                        "source",
                        "Unknown",
                    )
                )

            st.subheader("Chat History")

            for msg in get_chat():

                st.markdown(
                    f"**{msg['role']}** : {msg['message']}"
                )

    with tab2:

        if st.button("Generate Summary"):

            text = "\n".join(
                doc.page_content
                for doc in documents
            )

            st.write(
                summarize_document(text)
            )

    with tab3:

        if st.button("Extract Key Points"):

            text = "\n".join(
                doc.page_content
                for doc in documents
            )

            st.write(
                extract_key_points(text)
            )

    with tab4:

        if st.button("Generate Quiz"):

            text = "\n".join(
                doc.page_content
                for doc in documents
            )

            st.write(
                generate_quiz(text)
            )

else:

    st.info(
        "Upload one or more documents to begin."
    )