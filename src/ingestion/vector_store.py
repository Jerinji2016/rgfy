from typing import List
from langchain_core.documents import Document
from langchain_pinecone import PineconeVectorStore
from langchain_openai import OpenAIEmbeddings
from langchain_ollama import OllamaEmbeddings
from src.config import PINECONE_INDEX_NAME
from src.config import LLM_PROVIDER, OPENAI_API_KEY, OLLAMA_BASE_URL, OLLAMA_EMBEDDING_MODEL

class VectorStoreManager:
    def __init__(self):
        self.index_name = PINECONE_INDEX_NAME
        self.embedding_function = self._get_embedding_function()
        
        # Initialize Pinecone Vector Store
        # Note: PINECONE_API_KEY is read from env automatically by the library
        self.vector_store = PineconeVectorStore(
            index_name=self.index_name,
            embedding=self.embedding_function
        )

    def _get_embedding_function(self):
        match LLM_PROVIDER:
            case "openai":
                return OpenAIEmbeddings(api_key=OPENAI_API_KEY)
            case "ollama":
                return OllamaEmbeddings(
                    base_url=OLLAMA_BASE_URL,
                    model=OLLAMA_EMBEDDING_MODEL
                )
        raise ValueError(f"Unsupported LLM_PROVIDER: {LLM_PROVIDER}")

    def add_documents(self, documents: List[Document]):
        """Adds documents to the vector store."""
        if not documents:
            return
        
        self.vector_store.add_documents(documents)
        
    def as_retriever(self):
        return self.vector_store.as_retriever()
