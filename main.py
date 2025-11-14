import requests
import os
import sys

def get_weather(city_name, api_key):
    """
    Fetch weather data from OpenWeatherMap API for a given city.
    
    Args:
        city_name (str): Name of the city to get weather for
        api_key (str): OpenWeatherMap API key
    
    Returns:
        dict: Weather data if successful, None otherwise
    """
    # OpenWeatherMap API endpoint (using HTTPS for secure communication)
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    
    # Parameters for the API request
    params = {
        'q': city_name,
        'appid': api_key,
        'units': 'metric'  # Use metric units for Celsius
    }
    
    try:
        # Make API request
        response = requests.get(base_url, params=params, timeout=10)
        
        # Check if request was successful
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
    Display weather information in a formatted way.
    
    Args:
        weather_data (dict): Weather data from the API
    """
    # Extract relevant information from the API response
    city = weather_data['name']
    country = weather_data['sys']['country']
    temperature = weather_data['main']['temp']
    feels_like = weather_data['main']['feels_like']
    weather_condition = weather_data['weather'][0]['main']
    weather_description = weather_data['weather'][0]['description']
    humidity = weather_data['main']['humidity']
    wind_speed = weather_data['wind']['speed']
    
    # Display weather information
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
    
    # Get API key from environment variable
    api_key = os.getenv('OPENWEATHER_API_KEY')
    
    if not api_key:
        print("\n❌ Error: OPENWEATHER_API_KEY not found!")
        print("\nPlease set up your API key:")
        print("1. Go to https://openweathermap.org/api")
        print("2. Sign up for a free account")
        print("3. Get your API key from your account dashboard")
        print("4. Add it to your Replit Secrets as 'OPENWEATHER_API_KEY'")
        print("\nThe agent will ask you for the API key next.\n")
        sys.exit(1)
    
    # Get city name from user
    city_name = input("\n🏙️  Enter city name: ").strip()
    
    # Validate input
    if not city_name:
        print("\n❌ Error: City name cannot be empty!")
        return
    
    print(f"\n🔍 Fetching weather data for '{city_name}'...")
    
    # Fetch weather data
    weather_data = get_weather(city_name, api_key)
    
    # Display weather information if data was retrieved successfully
    if weather_data:
        display_weather(weather_data)
    else:
        print("\n💡 Tip: Make sure to enter the city name in English (e.g., 'London', 'Paris', 'Tokyo')")


if __name__ == "__main__":
    main()
