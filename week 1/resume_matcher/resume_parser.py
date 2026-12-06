import pymupdf
from docx import Document
from pathlib import Path


def extract_text(file_path):

    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":

        with pymupdf.open(file_path) as doc:
            text = "\n".join(
                page.get_text() for page in doc
            )

        return text

    elif extension == ".docx":

        doc = Document(file_path)

        text = "\n".join(
            paragraph.text
            for paragraph in doc.paragraphs
        )

        return text

    else:
        raise ValueError("Unsupported file format")