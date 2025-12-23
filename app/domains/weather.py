import requests
import re
from app.config import WEATHER_API_KEY

def weather_node(state):
    question = state["question"].lower()
    
    # Extract city name - remove punctuation
    city_match = re.search(r'weather.*?in\s+(\w+)', question)
    if city_match:
        city = city_match.group(1)
    else:
        city = state["question"].split()[-1].rstrip('?.,!').strip()
    
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
    
    try:
        res = requests.get(url, timeout=10)
        data = res.json()
        
        if res.status_code == 200 and "main" in data:
            temp = data['main']['temp']
            desc = data['weather'][0]['description']
            return {"answer": f"The weather in {city.title()} is {temp}°C with {desc}."}
        else:
            return {"answer": f"Could not find weather data for {city}."}
    except Exception as e:
        return {"answer": f"Weather service error: {str(e)}"}
