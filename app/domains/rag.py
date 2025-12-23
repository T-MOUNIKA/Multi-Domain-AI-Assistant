from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from app.utils.llm import get_llm
from app.rag.vectorstore import get_vectorstore

def rag_node(state):
    try:
        retriever = get_vectorstore().as_retriever(search_kwargs={"k": 3})
        docs = retriever.get_relevant_documents(state["question"])
        
        if not docs:
            return {"answer": "I don't have information about that topic in my documents."}
        
        context = "\n\n".join([doc.page_content for doc in docs])
        
        prompt = f"""Based on the following context, answer the question:

Context:
{context}

Question: {state["question"]}

Answer:"""
        
        llm = get_llm()
        response = llm.invoke(prompt)
        return {"answer": response.content}
    except Exception as e:
        return {"answer": f"Error processing question: {str(e)}"}
