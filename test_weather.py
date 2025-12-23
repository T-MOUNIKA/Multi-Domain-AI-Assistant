import requests
from app.config import WEATHER_API_KEY

city = "hyderabad"
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"

print(f"API Key: {WEATHER_API_KEY[:10]}...")
print(f"URL: {url}")

res = requests.get(url)
print(f"Status: {res.status_code}")
print(f"Response: {res.json()}")
