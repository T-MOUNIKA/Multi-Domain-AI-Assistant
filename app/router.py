# from app.utils.llm import get_llm

# def route_question(question: str) -> str:
#     # Simple keyword-based routing for reliability
#     question_lower = question.lower()
#     weather_keywords = ['weather', 'temperature', 'rain', 'snow', 'sunny', 'cloudy', 'forecast']
    
#     if any(keyword in question_lower for keyword in weather_keywords):
#         return "weather"
#     else:
#         return "document"

from app.utils.llm import get_llm

llm = get_llm()

def route_question(question: str) -> str:
    q = question.lower()

    weather_keywords = ['weather', 'temperature', 'rain', 'forecast', 'humidity', 'climate']

    if any(k in q for k in weather_keywords):
        return "weather"

    # fallback to LLM
    prompt = f"""
    Classify the question into:
    - weather
    - document

    Question: {question}
    Return ONLY the domain.
    """

    return llm.invoke(prompt).content.strip().lower()

