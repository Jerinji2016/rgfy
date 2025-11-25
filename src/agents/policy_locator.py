import os
from typing import List
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from src.config import POLICIES_DIR
from src.llm_factory import get_llm

class PolicyLocator:
    def __init__(self):
        self.llm = get_llm(temperature=0)
        self.policies_dir = POLICIES_DIR

    def list_policies(self) -> List[str]:
        """Lists all PDF files in the policies directory."""
        if not os.path.exists(self.policies_dir):
            return []
        return [f for f in os.listdir(self.policies_dir) if f.lower().endswith('.pdf')]

    def identify_policy(self, query: str) -> str:
        """Identifies the most relevant policy file for the given query."""
        policies = self.list_policies()
        if not policies:
            return "No policies found."

        policies_str = "\n".join(policies)
        
        prompt = ChatPromptTemplate.from_template(
            """You are a helpful HR assistant.
            Given the following list of policy files:
            {policies}
            
            Which ONE file is most relevant to the user's query: "{query}"?
            Return ONLY the filename. If none are relevant, return "None".
            """
        )

        chain = prompt | self.llm | StrOutputParser()
        
        try:
            result = chain.invoke({"policies": policies_str, "query": query})
            return result.strip()
        except Exception as e:
            return f"Error identifying policy: {e}"
