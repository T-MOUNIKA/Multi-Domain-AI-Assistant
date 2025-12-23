from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from app.config import CHROMA_PERSIST_DIR, OPENAI_API_KEY

def get_vectorstore():
    return Chroma(
        persist_directory=CHROMA_PERSIST_DIR,
        embedding_function=OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)
    )
