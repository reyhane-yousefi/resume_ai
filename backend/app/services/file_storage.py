from pathlib import Path
from uuid import uuid4
import shutil

from fastapi import UploadFile, HTTPException, status


class FileStorageService:
    ALLOWED_EXTENSIONS = {
        ".pdf",
        ".doc",
        ".docx",
    }

    UPLOAD_DIR = Path("uploads")

    @classmethod
    def save_resume(
        cls,
        file: UploadFile,
    ) -> str:
        extension = Path(file.filename).suffix.lower()

        if extension not in cls.ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only PDF, DOC and DOCX files are allowed.",
            )

        cls.UPLOAD_DIR.mkdir(
            parents=True,
            exist_ok=True,
        )

        filename = f"{uuid4()}{extension}"

        file_path = cls.UPLOAD_DIR / filename

        with file_path.open("wb") as buffer:
            shutil.copyfileobj(
                file.file,
                buffer,
            )

        return str(file_path)