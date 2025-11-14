import requests
import os
import sys
from dotenv import load_dotenv

# Load .env file from the same folder as this script
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))


def get_weather(city_name, api_key):
    """
    Fetch weather data from OpenWeatherMap API for a given city.
    """
    
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    
    params = {
        'q': city_name,
        'appid': api_key,
        'units': 'metric'
    }
    
    try:
        response = requests.get(base_url, params=params, timeout=10)
        
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            print(f"\n❌ Error: City '{city_name}' not found. Please check the spelling and try again.")
            return None
        elif response.status_code == 401:
            print("\n❌ Error: Invalid API key. Please check your OPENWEATHER_API_KEY.")
            return None
        else:
            print(f"\n❌ Error: Unable to fetch weather data (Status code: {response.status_code})")
            return None
            
    except requests.exceptions.Timeout:
        print("\n❌ Error: Request timed out. Please check your internet connection.")
        return None
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Connection error. Please check your internet connection.")
        return None
    except Exception as e:
        print(f"\n❌ Error: An unexpected error occurred: {str(e)}")
        return None


def display_weather(weather_data):
    """
    Display weather information nicely formatted.
    """
    city = weather_data['name']
    country = weather_data['sys']['country']
    temperature = weather_data['main']['temp']
    feels_like = weather_data['main']['feels_like']
    weather_condition = weather_data['weather'][0]['main']
    weather_description = weather_data['weather'][0]['description']
    humidity = weather_data['main']['humidity']
    wind_speed = weather_data['wind']['speed']
    
    print("\n" + "="*50)
    print(f"🌍 Weather in {city}, {country}")
    print("="*50)
    print(f"🌡️  Temperature: {temperature}°C (Feels like: {feels_like}°C)")
    print(f"☁️  Condition: {weather_condition} ({weather_description.capitalize()})")
    print(f"💧 Humidity: {humidity}%")
    print(f"💨 Wind Speed: {wind_speed} m/s")
    print("="*50 + "\n")


def main():
    """
    Main function to run the weather app.
    """
    print("\n🌤️  Welcome to the Python Weather App!")
    print("="*50)
    
    api_key = os.getenv('OPENWEATHER_API_KEY')

    if not api_key:
        print("\n❌ Error: OPENWEATHER_API_KEY not found!")
        print("\nPlease check your .env file inside your project folder.")
        print("Example:")
        print("OPENWEATHER_API_KEY=your_api_key_here\n")
        sys.exit(1)
    
    city_name = input("\n🏙️  Enter city name: ").strip()
    
    if not city_name:
        print("\n❌ Error: City name cannot be empty!")
        return
    
    print(f"\n🔍 Fetching weather data for '{city_name}'...")
    
    weather_data = get_weather(city_name, api_key)
    
    if weather_data:
        display_weather(weather_data)
    else:
        print("\n💡 Tip: Make sure to enter the city name in English (e.g., 'London', 'Paris', 'Tokyo')")


if __name__ == "__main__":
    main()
