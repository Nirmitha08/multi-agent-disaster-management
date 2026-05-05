    
import requests

API_KEY = "a4059488414a1fd7cb761377081446d5"

def get_weather():
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q=Bangalore&appid={API_KEY}&units=metric"
        res = requests.get(url, timeout=5)

        if res.status_code != 200:
            return {"rain": 0, "temp": 30}

        data = res.json()

        rain = data.get("rain", {}).get("1h", 0)
        temp = data.get("main", {}).get("temp", 30)

        return {"rain": rain, "temp": temp}

    except Exception:
        return {"rain": 0, "temp": 30}