import requests
from collections import defaultdict, Counter
from datetime import datetime

API_KEY = "23705cd00181d861a8a8a31aa744eac4"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

def get_weather(city):
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    response = requests.get(BASE_URL, params=params)
    data = response.json()

    if data.get("cod") != 200:
        print(f" City '{city}' not found. API response: {data}")
        return

    print(f"\n Weather Report ({datetime.now().strftime('%Y-%m-%d %H:%M')}):")
    print(f" City: {data['name']}")
    print(f" Temperature: {data['main']['temp']}°C")
    print(f" Humidity: {data['main']['humidity']}%")
    print(f" Wind Speed: {data['wind']['speed']} m/s")
    print(f" Description: {data['weather'][0]['description'].title()}")

def get_forecast(city):
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    response = requests.get(FORECAST_URL, params=params)
    data = response.json()

    if data.get("cod") != "200":
        print(f" Forecast not available for '{city}'. API response: {data}")
        return

    # Group by date
    daily_data = defaultdict(list)
    for entry in data["list"]:
        date = entry["dt_txt"].split(" ")[0]  # YYYY-MM-DD
        daily_data[date].append(entry)

    print("\n 5-Day Forecast (Daily Summary):\n")
    for date, entries in list(daily_data.items())[:5]:
        temps = [e["main"]["temp"] for e in entries]
        descriptions = [e["weather"][0]["description"].title() for e in entries]
        min_temp = min(temps)
        max_temp = max(temps)
        avg_temp = round(sum(temps) / len(temps), 1)
        most_common_desc = Counter(descriptions).most_common(1)[0][0]

        date_fmt = datetime.strptime(date, "%Y-%m-%d").strftime("%a %d %b")
        print(f" {date_fmt} → 🌡 {avg_temp}°C (Min: {min_temp}°C / Max: {max_temp}°C), ☁️ {most_common_desc}")

def main():
    while True:
        city = input("\nEnter city name (or 'exit' to quit): ")
        if city.lower() == "exit":
            print("Exiting Weather App. Stay safe!")
            break

        get_weather(city)
        show_forecast = input(" Show 5-day forecast? (yes/no): ").strip().lower()
        if show_forecast in ["yes", "y"]:
            get_forecast(city)

if __name__ == "__main__":
    main()
