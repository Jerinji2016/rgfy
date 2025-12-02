import pytest
from unittest.mock import MagicMock, patch
from src.agents.section_retriever import SectionRetriever
from langchain_core.documents import Document

@patch('src.agents.section_retriever.VectorStoreManager')
def test_retrieve_sections_with_policies(MockVSM):
    # Setup mock
    mock_vsm_instance = MockVSM.return_value
    mock_vector_store = MagicMock()
    mock_vsm_instance.vector_store = mock_vector_store
    
    mock_vector_store.similarity_search.return_value = [
        Document(page_content="Content 1", metadata={"source": "policy1.pdf"}),
        Document(page_content="Content 2", metadata={"source": "policy1.pdf"})
    ]
    
    retriever = SectionRetriever()
    results = retriever.retrieve_sections("query", ["policy1.pdf"])
    
    # Verify results
    assert len(results) == 2
    assert results[0].page_content == "Content 1"
    
    # Verify filter construction
    mock_vector_store.similarity_search.assert_called_once()
    call_args = mock_vector_store.similarity_search.call_args
    assert call_args[0][0] == "query" # query arg
    assert call_args[1]['k'] == 5
    assert call_args[1]['filter'] == {"source": {"$in": ["policy1.pdf"]}}

@patch('src.agents.section_retriever.VectorStoreManager')
def test_retrieve_sections_no_policies(MockVSM):
    # Setup mock
    mock_vsm_instance = MockVSM.return_value
    mock_vector_store = MagicMock()
    mock_vsm_instance.vector_store = mock_vector_store
    
    retriever = SectionRetriever()
    retriever.retrieve_sections("query", [])
    
    # Verify filter is None
    call_args = mock_vector_store.similarity_search.call_args
    assert call_args[1]['filter'] is None
