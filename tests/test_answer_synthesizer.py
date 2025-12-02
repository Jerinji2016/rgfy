import pytest
from unittest.mock import MagicMock, patch
from src.agents.answer_synthesizer import AnswerSynthesizer
from langchain_core.documents import Document

@patch('src.agents.answer_synthesizer.get_llm')
def test_synthesize_answer(mock_get_llm):
    # Setup mock LLM
    mock_llm_instance = MagicMock()
    mock_get_llm.return_value = mock_llm_instance
    # Mock the chain invocation (since we can't easily mock the pipe operator | structure directly without more complex setup, 
    # we'll trust the chain construction and mock the invoke if possible, or just test the class methods)
    
    # Actually, mocking the chain execution is tricky with the pipe syntax. 
    # A better approach for unit testing the logic is to verify the context formatting.
    
    synthesizer = AnswerSynthesizer()
    # Mock the chain attribute directly to avoid real LLM calls
    synthesizer.chain = MagicMock()
    synthesizer.chain.invoke.return_value = "This is the answer."
    
    docs = [
        Document(page_content="Policy Section 1"),
        Document(page_content="Policy Section 2")
    ]
    
    answer = synthesizer.synthesize_answer("What is the policy?", docs)
    
    assert answer == "This is the answer."
    
    # Verify invoke was called with correct context
    synthesizer.chain.invoke.assert_called_once()
    call_args = synthesizer.chain.invoke.call_args[0][0]
    assert "Policy Section 1" in call_args["context"]
    assert "Policy Section 2" in call_args["context"]
    assert call_args["question"] == "What is the policy?"

def test_synthesize_answer_no_context():
    synthesizer = AnswerSynthesizer()
    answer = synthesizer.synthesize_answer("Query", [])
    assert "couldn't find any relevant policy" in answer
