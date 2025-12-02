# rgfy - Agentic RAG for Policy Documents

An agentic Retrieval-Augmented Generation (RAG) system for querying Beinex company policy documents.

## Features

- **Policy Locator Agent**: Identifies relevant policy documents based on user queries
- **Section Retriever Agent**: Retrieves relevant text chunks from Pinecone vector database
- **Answer Synthesizer Agent**: Generates accurate answers using Ollama (gpt-oss:20b)
- **RAG Controller**: Orchestrates the entire pipeline
- **Interactive CLI**: User-friendly command-line interface

## Architecture

```
User Query
    ↓
Policy Locator (LLM) → Identify relevant policy
    ↓
Section Retriever (Pinecone) → Retrieve context chunks
    ↓
Answer Synthesizer (LLM) → Generate answer
    ↓
Formatted Response
```

## Setup

### Prerequisites

- Python 3.9+
- Ollama with models:
  - `gpt-oss:20b` (for answer generation)
  - `nomic-embed-text:v1.5` (for embeddings)
- Pinecone account and API key

### Installation

1. Clone the repository:
```bash
cd rgfy
```

2. Create virtual environment and install dependencies:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

3. Configure environment variables:
Create a `.env` file in the project root:
```bash
# LLM Provider (openai or ollama)
LLM_PROVIDER=ollama

# Ollama Configuration
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=gpt-oss:20b
OLLAMA_EMBEDDING_MODEL=nomic-embed-text:v1.5

# Pinecone Configuration
PINECONE_API_KEY=your_pinecone_api_key_here
PINECONE_INDEX_NAME=default

# Optional: OpenAI (if using OpenAI instead of Ollama)
# OPENAI_API_KEY=your_openai_api_key_here
```

4. Ingest policy documents:
```bash
# Place your PDF files in the policies/ directory
python -m src.ingestion.ingest
```

## Usage

### Interactive CLI

```bash
python -m src.cli
```

Example session:
```
🤔 Your question: What is the whistleblower policy?

📄 Policy: beinex-whistleblower-policy.pdf

💬 Answer:
The Whistleblower Policy enables employees to report unethical behavior,
misconduct, or violations safely without fear of retaliation...

📚 Sources:
  • beinex-whistleblower-policy.pdf, Page 1.0
  • beinex-whistleblower-policy.pdf, Page 2.0
```

### Programmatic Usage

```python
from src.agents.controller import RAGController

controller = RAGController()
result = controller.answer_query("What is the remote work policy?")

print(result['answer'])
print(result['policy'])
print(result['sources'])
```

## Project Structure

```
rgfy/
├── src/
│   ├── agents/
│   │   ├── policy_locator.py      # Policy identification
│   │   ├── section_retriever.py   # Context retrieval
│   │   ├── answer_synthesizer.py  # Answer generation
│   │   └── controller.py           # RAG orchestration
│   ├── ingestion/
│   │   ├── pdf_processor.py        # PDF cleaning & chunking
│   │   ├── vector_store.py         # Pinecone integration
│   │   └── ingest.py               # Ingestion script
│   ├── config.py                   # Configuration
│   ├── llm_factory.py              # LLM abstraction
│   └── cli.py                      # CLI interface
├── tests/                          # Unit tests
├── policies/                       # PDF policy documents
├── requirements.txt
└── README.md
```

## Testing

Run all tests:
```bash
pytest
```

Run specific test file:
```bash
pytest tests/test_controller.py
```

## Configuration

### LLM Provider

Switch between OpenAI and Ollama by changing `LLM_PROVIDER` in `.env`:
- `ollama` - Use local Ollama models (default)
- `openai` - Use OpenAI API

### Vector Database

Currently uses Pinecone. Ensure your index has:
- **Dimensions**: 768 (for nomic-embed-text:v1.5)
- **Metric**: cosine

## Development

### Adding New Policies

1. Place PDF files in `policies/` directory
2. Run ingestion: `python -m src.ingestion.ingest`
3. Verify: Check Pinecone console for new vectors

### Customizing Chunk Size

Edit `src/ingestion/pdf_processor.py`:
```python
def __init__(self, chunk_size=500, chunk_overlap=100):
```

## License

MIT

## Contributors

- Manesh
