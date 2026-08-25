from app.ai.reader.pdf_reader import PDFReaderService


class ReaderService:

    @staticmethod
    def extract_text(
        file_path: str,
    ) -> str:

        return PDFReaderService.extract_text(
            file_path,
        )