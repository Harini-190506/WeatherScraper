import requests
import pandas as pd
import os

# Absolute path fix for OneDrive issue
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

# Create data folder safely
os.makedirs(DATA_DIR, exist_ok=True)

city = "Chennai"
url = f"https://wttr.in/{city}?format=j1"

print(f"Fetching weather data for: {city}")

response = requests.get(url)

if response.status_code != 200:
    print("Error fetching data!")
    exit()

weather_data = response.json()
current = weather_data["current_condition"][0]

temperature = current["temp_C"]
weather_desc = current["weatherDesc"][0]["value"]
humidity = current["humidity"]
wind_speed = current["windspeedKmph"]

print("\n--- Current Weather ---")
print(f"City: {city}")
print(f"Temperature: {temperature} °C")
print(f"Condition: {weather_desc}")
print(f"Humidity: {humidity}%")
print(f"Wind Speed: {wind_speed} km/h")

# Save to CSV safely using absolute path
csv_path = os.path.join(DATA_DIR, "weather_report.csv")

df = pd.DataFrame([{
    "City": city,
    "Temperature (°C)": temperature,
    "Condition": weather_desc,
    "Humidity (%)": humidity,
    "Wind Speed (km/h)": wind_speed
}])

df.to_csv(csv_path, index=False)

print(f"\nWeather data saved → {csv_path}")
