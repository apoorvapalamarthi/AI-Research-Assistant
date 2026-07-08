"""
Utility Functions
"""

from pathlib import Path


UPLOAD_FOLDER = Path("data/uploads")


def create_directories():

    UPLOAD_FOLDER.mkdir(
        parents=True,
        exist_ok=True,
    )

    Path("data/vector_store").mkdir(
        parents=True,
        exist_ok=True,
    )


def save_uploaded_file(uploaded_file):

    file_path = UPLOAD_FOLDER / uploaded_file.name

    with open(file_path, "wb") as file:

        file.write(uploaded_file.getbuffer())

    return str(file_path)