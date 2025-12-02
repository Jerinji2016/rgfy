import re
from typing import List
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

class PDFProcessor:
    def __init__(self, chunk_size=1000, chunk_overlap=200):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

    def clean_text(self, text: str) -> str:
        """
        Removes common headers/footers and page numbers.
        This is a heuristic-based approach.
        """
        lines = text.split('\n')
        cleaned_lines = []
        for line in lines:
            # Remove lines that look like page numbers (e.g., "Page 1 of 10", "1")
            if re.match(r'^\s*(Page\s+\d+(\s+of\s+\d+)?|\d+)\s*$', line, re.IGNORECASE):
                continue
            # Remove confidential markers
            if re.match(r'^\s*(Confidential|Internal Use Only)\s*$', line, re.IGNORECASE):
                continue
            cleaned_lines.append(line)
        return '\n'.join(cleaned_lines)

    def process_pdf(self, file_path: str) -> List[Document]:
        """
        Loads a PDF, cleans the text, and splits it into chunks.
        """
        loader = PyPDFLoader(file_path)
        raw_docs = loader.load()

        print(f"  -> Raw docs: {len(raw_docs)}")
        
        cleaned_docs = []
        for doc in raw_docs:
            cleaned_text = self.clean_text(doc.page_content)
            # Update the page content with cleaned text
            doc.page_content = cleaned_text
            # Ensure source metadata is just the filename, not full path
            doc.metadata["source"] = file_path.split("/")[-1]
            cleaned_docs.append(doc)
        return self.text_splitter.split_documents(cleaned_docs)
    