from app.rag.vectorstore import get_vectorstore

# Test retrieval
vs = get_vectorstore()
docs = vs.similarity_search("docker", k=3)
print(f"Found {len(docs)} documents")
for i, doc in enumerate(docs):
    print(f"Doc {i+1}: {doc.page_content[:200]}...")