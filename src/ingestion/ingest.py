import os
from src.config import POLICIES_DIR
from src.ingestion.pdf_processor import PDFProcessor
from src.ingestion.vector_store import VectorStoreManager

def ingest_policies():
    print(f"Starting ingestion from {POLICIES_DIR}...")
    
    processor = PDFProcessor()
    vector_store_manager = VectorStoreManager()
    
    if not os.path.exists(POLICIES_DIR):
        print("Policies directory not found.")
        return

    pdf_files = [f for f in os.listdir(POLICIES_DIR) if f.lower().endswith('.pdf')]
    
    total_docs = 0
    for pdf_file in pdf_files:
        file_path = os.path.join(POLICIES_DIR, pdf_file)
        print(f"Processing {file_path}...")
        
        chunks = processor.process_pdf(file_path)
        vector_store_manager.add_documents(chunks)
        total_docs += len(chunks)
        print(f"  -> Added {len(chunks)} chunks.")

    print(f"Ingestion complete. Total chunks added: {total_docs}")

if __name__ == "__main__":
    ingest_policies()
