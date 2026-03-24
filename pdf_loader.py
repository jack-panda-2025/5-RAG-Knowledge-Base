from pypdf import PdfReader


class PDFLoader:

    def load(self, file_path):
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        print(f"Loaded {len(reader.pages)} pages from {file_path}")
        return text
