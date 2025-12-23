import os
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from app.config import DOCS_PATH
from app.rag.vectorstore import get_vectorstore

def ingest_pdfs():
    docs = []
    for f in os.listdir(DOCS_PATH):
        file_path = os.path.join(DOCS_PATH, f)
        if f.endswith(".pdf"):
            docs.extend(PyPDFLoader(file_path).load())
        elif f.endswith(".txt"):
            docs.extend(TextLoader(file_path).load())
    
    if not docs:
        print("No documents found to ingest")
        return
        
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_documents(docs)
    vs = get_vectorstore()
    vs.add_documents(chunks)
    print(f"Ingested {len(chunks)} document chunks")
