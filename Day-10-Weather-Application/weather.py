
import requests
import os


def load_env_file(path):
    """Load KEY=VALUE entries from a .env file without external packages."""
    if not os.path.isfile(path):
        return

    with open(path, "r", encoding="utf-8") as env_file:
        for line in env_file:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue

            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = value


load_env_file(os.path.join(os.path.dirname(__file__), ".env"))

api_key = os.getenv("WEATHER_API_KEY")

if not api_key:
    print("API key not found! Check your .env file.")
else:
    city = input("Enter city name: ")

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:
        print("\nCity:", city)
        print("Temperature:", data["main"]["temp"], "°C")
        print("Weather:", data["weather"][0]["description"])
        print("Humidity:", data["main"]["humidity"], "%")
    else:
        print("Error Code:", response.status_code)
        print("Error Message:", data.get("message", "Unknown error"))
