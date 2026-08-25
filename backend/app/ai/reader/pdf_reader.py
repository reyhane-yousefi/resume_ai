from pathlib import Path

from pypdf import PdfReader


class PDFReaderService:

    @staticmethod
    def extract_text(
        file_path: str,
    ) -> str:

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                "Resume file not found."
            )

        reader = PdfReader(
            str(path)
        )

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text.strip()