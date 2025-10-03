import requests

def get_weather(city, api_key):
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric",  # Celsius
        "lang": "en"
    }
    
    try:
        response = requests.get(base_url, params=params)
        data = response.json()
        
        if response.status_code == 200:
            city_name = data["name"]
            country = data["sys"]["country"]
            temp = data["main"]["temp"]
            feels_like = data["main"]["feels_like"]
            humidity = data["main"]["humidity"]
            weather_desc = data["weather"][0]["description"]
            
            print(f"\n🌍 Weather in {city_name}, {country}:")
            print(f"🌡️ Temperature: {temp}°C (feels like {feels_like}°C)")
            print(f"💧 Humidity: {humidity}%")
            print(f"☁️ Condition: {weather_desc}")
        
        else:
            print(f"⚠️ Error: {data.get('message', 'Failed to fetch weather')}")
    
    except Exception as e:
        print("❌ An error occurred:", e)


if __name__ == "__main__":
    API_KEY = "e9b6f6b967f736117fb62503e053c4db"  
    city = input("Enter city name: ")
    get_weather(city, API_KEY)
