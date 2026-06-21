import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv("API_KEY")


def get_weather(city):
    try:
        if not API_KEY:
            raise ValueError("API key not found. Please check your .env file.")

        url = "https://api.openweathermap.org/data/2.5/weather"

        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }

        response = requests.get(url, params=params, timeout=15)

        # Raise an exception for bad HTTP status codes
        response.raise_for_status()

        data = response.json()

        if data["cod"] != 200:
            raise Exception(data["message"])

        print("\nWeather Information")
        print(f"City: {data['name']}")
        print(f"Temperature: {data['main']['temp']}°C")
        print(f"Condition: {data['weather'][0]['description'].title()}")
        print(f"Humidity: {data['main']['humidity']}%")
        print(f"Wind Speed: {data['wind']['speed']} m/s")

    except ValueError as ve:
        print(f"{ve}")

    except requests.exceptions.Timeout:
        print("Request timed out. Please try again.")

    except requests.exceptions.ConnectionError:
        print("No internet connection.")

    except requests.exceptions.HTTPError:
        print("City not found. Please enter a valid city name.")

    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def main():
    try:
        city = input("Enter city name: ").strip()

        if not city:
            raise ValueError("City name cannot be empty.")

        get_weather(city)

    except ValueError as ve:
        print(f"{ve}")


if __name__ == "__main__":
    main()