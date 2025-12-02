from typing import List
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from src.llm_factory import get_llm

class AnswerSynthesizer:
    def __init__(self):
        self.llm = get_llm()
        self.prompt = ChatPromptTemplate.from_template("""
        You are a helpful HR assistant for Beinex. 
        Answer the user's question based ONLY on the following context from the company policies.
        If the answer is not in the context, say "I don't have enough information in the provided policies."
        
        Context:
        {context}
        
        Question:
        {question}
        """)
        self.chain = self.prompt | self.llm | StrOutputParser()

    def synthesize_answer(self, query: str, context_chunks: List[Document]) -> str:
        """
        Generates an answer based on the query and retrieved context.
        """
        if not context_chunks:
            return "I couldn't find any relevant policy sections to answer your question."

        # Format context
        context_text = "\n\n".join([doc.page_content for doc in context_chunks])
        
        print(f"Synthesizing answer for query: '{query}' with {len(context_chunks)} chunks of context.")
        
        try:
            response = self.chain.invoke({
                "context": context_text,
                "question": query
            })
            return response
        except Exception as e:
            print(f"Error during synthesis: {e}")
            return "Sorry, I encountered an error while generating the answer."
