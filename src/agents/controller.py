from typing import Dict, List, Optional
from src.agents.policy_locator import PolicyLocator
from src.agents.section_retriever import SectionRetriever
from src.agents.answer_synthesizer import AnswerSynthesizer

class RAGController:
    def __init__(self):
        self.policy_locator = PolicyLocator()
        self.section_retriever = SectionRetriever()
        self.answer_synthesizer = AnswerSynthesizer()

    def answer_query(self, query: str) -> Dict[str, any]:
        """
        Main entry point for the RAG system.
        
        Args:
            query: The user's question
            
        Returns:
            A dictionary containing:
            - answer: The generated answer
            - policy: The policy file used (or None)
            - sources: List of source metadata
            - error: Error message if any step failed
        """
        print(f"\n{'='*60}")
        print(f"Processing query: '{query}'")
        print(f"{'='*60}\n")
        
        # Step 1: Identify relevant policy
        policy, error = self._identify_policy(query)
        if error:
            return error
        
        # Step 2: Retrieve relevant sections
        context_chunks, error = self._retrieve_sections(query, policy)
        if error:
            return error
        
        # Step 3: Synthesize answer
        return self._synthesize_answer(query, policy, context_chunks)

    def _identify_policy(self, query: str) -> tuple:
        """
        Step 1: Identify the relevant policy for the query.
        
        Returns:
            (policy_name, error_dict) - error_dict is None if successful
        """
        print("Step 1: Identifying relevant policy...")
        try:
            policy = self.policy_locator.identify_policy(query)
            if not policy:
                return None, {
                    "answer": "I couldn't identify which policy is relevant to your question. Could you please be more specific?",
                    "policy": None,
                    "sources": [],
                    "error": "No policy identified"
                }
            print(f"  → Identified policy: {policy}\n")
            return policy, None
        except Exception as e:
            print(f"  → Error: {e}\n")
            return None, {
                "answer": "Sorry, I encountered an error while identifying the relevant policy.",
                "policy": None,
                "sources": [],
                "error": str(e)
            }

    def _retrieve_sections(self, query: str, policy: str) -> tuple:
        """
        Step 2: Retrieve relevant sections from the identified policy.
        
        Returns:
            (context_chunks, error_dict) - error_dict is None if successful
        """
        print("Step 2: Retrieving relevant sections...")
        try:
            context_chunks = self.section_retriever.retrieve_sections(query, [policy])
            if not context_chunks:
                return None, {
                    "answer": f"I found the policy '{policy}' but couldn't find any relevant sections to answer your question.",
                    "policy": policy,
                    "sources": [],
                    "error": "No relevant sections found"
                }
            print(f"  → Retrieved {len(context_chunks)} chunks\n")
            return context_chunks, None
        except Exception as e:
            print(f"  → Error: {e}\n")
            return None, {
                "answer": "Sorry, I encountered an error while retrieving policy sections.",
                "policy": policy,
                "sources": [],
                "error": str(e)
            }

    def _synthesize_answer(self, query: str, policy: str, context_chunks: List) -> Dict[str, any]:
        """
        Step 3: Synthesize the final answer from the retrieved context.
        
        Returns:
            Response dictionary with answer, policy, sources, and error
        """
        print("Step 3: Synthesizing answer...")
        try:
            answer = self.answer_synthesizer.synthesize_answer(query, context_chunks)
            
            # Extract source metadata
            sources = []
            for chunk in context_chunks:
                source_info = {
                    "file": chunk.metadata.get("source", "Unknown"),
                    "page": chunk.metadata.get("page", "Unknown")
                }
                if source_info not in sources:
                    sources.append(source_info)
            
            print(f"  → Answer generated\n")
            
            return {
                "answer": answer,
                "policy": policy,
                "sources": sources,
                "error": None
            }
        except Exception as e:
            print(f"  → Error: {e}\n")
            return {
                "answer": "Sorry, I encountered an error while generating the answer.",
                "policy": policy,
                "sources": [],
                "error": str(e)
            }
