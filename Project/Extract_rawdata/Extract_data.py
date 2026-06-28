from PyPDF2 import PdfReader

class ExtractRawData():
    # def __init__(self, pdf_docs):
    #     self.pdf_docs = pdf_docs
    def get_pdf_text(self,pdf_docs):
        text = ""
        for doc in pdf_docs:
            pdf_reader = PdfReader(doc)
            for page in pdf_reader.pages:
                # text += page.extract_text()
                text += page.extract_text() or ""
        return text