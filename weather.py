import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OPENWEATHER_KEY")

def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&lang=pt_br&units=metric"
    res = requests.get(url)
    if res.status_code != 200:
        return "Cidade não encontrada."
    
    data = res.json()
    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"]
    return f"{city.title()}: {temp}°C, {desc}"
