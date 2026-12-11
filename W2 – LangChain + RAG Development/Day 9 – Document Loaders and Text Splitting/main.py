from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader


pdf_path = Path(__file__).resolve().parent / "documents" / "python_guide.pdf"

loader = PyPDFLoader(str(pdf_path))

documents = loader.load()

# print(documents)
for document in documents:

    print(document.page_content)