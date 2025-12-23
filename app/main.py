from fastapi import FastAPI
from pydantic import BaseModel
from app.graph import build_graph

app = FastAPI()
graph = build_graph()

class Query(BaseModel):
    question: str

@app.get("/")
def root():
    return {"message": "Multi-Domain AI Assistant API", "endpoints": {"/ask": "POST - Ask a question"}}

@app.post("/ask")
def ask(query: Query):
    result = graph.invoke({"question": query.question})
    return {"answer": result["answer"]}
