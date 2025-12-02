from typing import List, Optional
from langchain_core.documents import Document
from src.ingestion.vector_store import VectorStoreManager

class SectionRetriever:
    def __init__(self):
        self.vector_store_manager = VectorStoreManager()

    def retrieve_sections(self, query: str, policies: List[str], k: int = 5) -> List[Document]:
        """
        Retrieves relevant sections from the vector store based on the query and policy filenames.
        
        Args:
            query: The user's query string.
            policies: A list of filenames to filter by (e.g., ["policy.pdf"]).
            k: The number of documents to retrieve.
            
        Returns:
            A list of relevant Documents.
        """
        # Construct Pinecone filter
        if not policies:
            # If no policies are specified, we search everything.
            # This might happen if the Policy Locator failed to identify a specific policy
            # but we still want to try finding an answer.
            search_filter = None
        else:
            # Pinecone filter syntax for "IN" operator
            search_filter = {"source": {"$in": policies}}

        print(f"Retrieving sections for query: '{query}' with filter: {search_filter}")
        
        try:
            results = self.vector_store_manager.vector_store.similarity_search(
                query,
                k=k,
                filter=search_filter
            )
            return results
        except Exception as e:
            print(f"Error during retrieval: {e}")
            return []
