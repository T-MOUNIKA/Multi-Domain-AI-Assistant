#!/usr/bin/env python3
from app.rag.ingest import ingest_pdfs

if __name__ == "__main__":
    print("Initializing ChromaDB with documents...")
    ingest_pdfs()
    print("ChromaDB initialized successfully!")