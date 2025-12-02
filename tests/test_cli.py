"""
Test script to verify CLI functionality without manual interaction.
"""
from src.agents.controller import RAGController

def test_cli_functionality():
    """Test the core CLI functionality programmatically."""
    print("\n" + "="*60)
    print("  Testing CLI Functionality")
    print("="*60 + "\n")
    
    controller = RAGController()
    
    # Test queries
    test_queries = [
        "What is the whistleblower policy?",
        "How do I report a complaint?"
    ]
    
    for i, query in enumerate(test_queries, 1):
        print(f"\nTest Query {i}: {query}")
        print("-" * 40)
        
        result = controller.answer_query(query)
        
        print(f"\n✓ Policy: {result.get('policy', 'None')}")
        print(f"✓ Answer length: {len(result.get('answer', ''))} characters")
        print(f"✓ Sources: {len(result.get('sources', []))} items")
        print(f"✓ Error: {result.get('error', 'None')}")
    
    print("\n" + "="*60)
    print("  CLI functionality test complete!")
    print("="*60 + "\n")

if __name__ == "__main__":
    test_cli_functionality()
