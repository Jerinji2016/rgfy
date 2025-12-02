import pytest
from unittest.mock import MagicMock, patch
from langchain_core.documents import Document
from src.ingestion.pdf_processor import PDFProcessor

def test_clean_text():
    processor = PDFProcessor()
    text = """
    Page 1 of 10
    This is some content.
    Confidential
    More content.
    """
    cleaned = processor.clean_text(text)
    assert "Page 1 of 10" not in cleaned
    assert "Confidential" not in cleaned
    assert "This is some content." in cleaned

@patch('src.ingestion.pdf_processor.PyPDFLoader')
def test_process_pdf(MockLoader):
    # Setup mock
    mock_loader = MockLoader.return_value
    mock_loader.load.return_value = [
        Document(page_content="Page 1\nContent A", metadata={"source": "/path/to/file.pdf", "page": 1}),
        Document(page_content="Content B", metadata={"source": "/path/to/file.pdf", "page": 2})
    ]
    
    processor = PDFProcessor(chunk_size=50, chunk_overlap=0)
    docs = processor.process_pdf("/path/to/file.pdf")
    
    assert len(docs) > 0
    assert docs[0].metadata["source"] == "file.pdf"
    assert "Page 1" not in docs[0].page_content
    assert "Content A" in docs[0].page_content
