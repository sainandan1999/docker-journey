import os
import requests
import sys

API_KEY = os.getenv("OPENWEATHER_API_KEY")
CITY = sys.argv[1] if len(sys.argv) > 1 else "London"

if not API_KEY:
    raise ValueError("⚠️ Please set OPENWEATHER_API_KEY as an environment variable!")

url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

response = requests.get(url=url)

if response.status_code == 200:
    data = response.json()
    print(f"🌍 Weather in {CITY}: {data['main']['temp']}°C, {data['weather'][0]['description']}")
else:
    print(f"❌ Failed to fetch weather data. Response: {response.text}")