from langgraph.graph import StateGraph, END
from app.state import GraphState
from app.router import route_question
from app.domains.weather import weather_node
from app.domains.rag import rag_node

def router_node(state):
    domain = route_question(state["question"])
    return {"domain": domain}

def build_graph():
    graph = StateGraph(GraphState)
    graph.add_node("router", router_node)
    graph.add_node("weather", weather_node)
    graph.add_node("document", rag_node)
    graph.set_entry_point("router")
    graph.add_conditional_edges(
        "router",
        lambda state: state["domain"],
        {"weather": "weather", "document": "document"}
    )
    graph.add_edge("weather", END)
    graph.add_edge("document", END)
    return graph.compile()
