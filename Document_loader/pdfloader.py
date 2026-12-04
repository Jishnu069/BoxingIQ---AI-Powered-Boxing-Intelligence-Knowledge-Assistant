from pathlib import Path
from pypdf import PdfReader


class PDFLoader:

    def __init__(self, file_path):
        self.file_path = Path(file_path)

        if not self.file_path.exists():
            raise FileNotFoundError(
                f"PDF file not found: {self.file_path}"
            )

        if self.file_path.suffix.lower() != ".pdf":
            raise ValueError("The provided file is not a PDF.")

    def load_pdf(self):

        reader = PdfReader(str(self.file_path))

        documents = []

        for page_number, page in enumerate(reader.pages, start=1):

            text = page.extract_text()

            if text and text.strip():

                documents.append({
                    "page_content": text.strip(),
                    "metadata": {
                        "source": self.file_path.name,
                        "page": page_number
                    }
                })

        if not documents:
            raise ValueError(
                "No extractable text found in the PDF."
            )

        print("=" * 60)
        print("PDF LOADING COMPLETED")
        print("=" * 60)
        print(f"PDF Name       : {self.file_path.name}")
        print(f"Total Pages    : {len(reader.pages)}")
        print(f"Extracted Pages: {len(documents)}")
        print("=" * 60)

        return documents