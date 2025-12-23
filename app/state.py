from typing import TypedDict, Optional

class GraphState(TypedDict):
    question: str
    domain: Optional[str]
    answer: Optional[str]
