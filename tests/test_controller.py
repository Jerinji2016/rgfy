import pytest
from unittest.mock import MagicMock, patch
from src.agents.controller import RAGController
from langchain_core.documents import Document

@patch('src.agents.controller.PolicyLocator')
@patch('src.agents.controller.SectionRetriever')
@patch('src.agents.controller.AnswerSynthesizer')
def test_answer_query_success(MockSynthesizer, MockRetriever, MockLocator):
    # Setup mocks
    mock_locator = MockLocator.return_value
    mock_retriever = MockRetriever.return_value
    mock_synthesizer = MockSynthesizer.return_value
    
    mock_locator.identify_policy.return_value = "policy.pdf"
    mock_retriever.retrieve_sections.return_value = [
        Document(page_content="Content", metadata={"source": "policy.pdf", "page": 1})
    ]
    mock_synthesizer.synthesize_answer.return_value = "This is the answer."
    
    controller = RAGController()
    result = controller.answer_query("What is the policy?")
    
    assert result["answer"] == "This is the answer."
    assert result["policy"] == "policy.pdf"
    assert len(result["sources"]) == 1
    assert result["error"] is None

@patch('src.agents.controller.PolicyLocator')
@patch('src.agents.controller.SectionRetriever')
@patch('src.agents.controller.AnswerSynthesizer')
def test_answer_query_no_policy(MockSynthesizer, MockRetriever, MockLocator):
    mock_locator = MockLocator.return_value
    mock_locator.identify_policy.return_value = None
    
    controller = RAGController()
    result = controller.answer_query("What is the policy?")
    
    assert "couldn't identify" in result["answer"]
    assert result["policy"] is None
    assert result["error"] == "No policy identified"

@patch('src.agents.controller.PolicyLocator')
@patch('src.agents.controller.SectionRetriever')
@patch('src.agents.controller.AnswerSynthesizer')
def test_answer_query_no_sections(MockSynthesizer, MockRetriever, MockLocator):
    mock_locator = MockLocator.return_value
    mock_retriever = MockRetriever.return_value
    
    mock_locator.identify_policy.return_value = "policy.pdf"
    mock_retriever.retrieve_sections.return_value = []
    
    controller = RAGController()
    result = controller.answer_query("What is the policy?")
    
    assert "couldn't find any relevant sections" in result["answer"]
    assert result["policy"] == "policy.pdf"
    assert result["error"] == "No relevant sections found"
