#!/usr/bin/env python3
"""
Interactive CLI for the Beinex Policy RAG System
"""
import sys
from src.agents.controller import RAGController

def print_banner():
    """Display welcome banner."""
    print("\n" + "="*60)
    print("  Beinex Policy Assistant - RAG System")
    print("="*60)
    print("\nAsk me anything about Beinex policies!")
    print("Type 'exit' or 'quit' to end the session.\n")

def print_response(result: dict):
    """Format and print the RAG response."""
    print("\n" + "-"*60)
    
    # Display identified policy
    if result.get("policy"):
        print(f"📄 Policy: {result['policy']}")
    
    # Display answer
    print(f"\n💬 Answer:")
    print(result['answer'])
    
    # Display sources
    if result.get("sources"):
        print(f"\n📚 Sources:")
        for source in result['sources']:
            print(f"  • {source['file']}, Page {source['page']}")
    
    # Display error if any
    if result.get("error"):
        print(f"\n⚠️  Error: {result['error']}")
    
    print("-"*60 + "\n")

def main():
    """Main CLI loop."""
    print_banner()
    
    # Initialize controller
    try:
        controller = RAGController()
    except Exception as e:
        print(f"❌ Error initializing RAG system: {e}")
        sys.exit(1)
    
    # Main interaction loop
    while True:
        try:
            # Get user input
            query = input("🤔 Your question: ").strip()
            
            # Check for exit commands
            if query.lower() in ['exit', 'quit', 'q']:
                print("\n👋 Thank you for using the Beinex Policy Assistant!\n")
                break
            
            # Skip empty queries
            if not query:
                continue
            
            # Process query
            result = controller.answer_query(query)
            
            # Display response
            print_response(result)
            
        except KeyboardInterrupt:
            print("\n\n👋 Thank you for using the Beinex Policy Assistant!\n")
            break
        except Exception as e:
            print(f"\n❌ Unexpected error: {e}\n")

if __name__ == "__main__":
    main()
