import os
import uuid

from fastapi import UploadFile

from app.ai.pdf_reader import extract_text_from_pdf
from app.ai.analyzer import analyze_resume


UPLOAD_DIR = "app/uploads"


def save_uploaded_file(file: UploadFile) -> str:
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    extension = os.path.splitext(file.filename)[1]

    filename = f"{uuid.uuid4()}{extension}"

    file_path = os.path.join(
        UPLOAD_DIR,
        filename,
    )

    with open(file_path, "wb") as buffer:
        buffer.write(file.file.read())

    return file_path


def analyze_uploaded_resume(
    file_path: str,
) -> str:
    text = extract_text_from_pdf(file_path)

    analysis = analyze_resume(text)

    return analysis