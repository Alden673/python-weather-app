# Python Weather App

A simple command-line weather application that fetches real-time weather data from OpenWeatherMap API.

## Features

- Get current weather for any city worldwide
- Display temperature in Celsius
- Show weather conditions (Clear, Clouds, Rain, etc.)
- Display humidity percentage
- Show wind speed in m/s
- Clean error handling for invalid cities
- User-friendly interface

## Requirements

- Python 3.11+
- `requests` library

## How to Run

1. Make sure you have your OpenWeatherMap API key set up in Replit Secrets
2. Run the application:
   ```bash
   python main.py
   ```
3. Enter a city name when prompted
4. View the weather information!

## How to Get Your Own OpenWeatherMap API Key

Follow these simple steps to get a free API key:

### Step 1: Visit OpenWeatherMap
Go to [https://openweathermap.org/api](https://openweathermap.org/api)

### Step 2: Sign Up
- Click on the "Sign Up" button in the top right corner
- Fill in your details:
  - Username
  - Email address
  - Password
- Agree to the terms and conditions
- Click "Create Account"

### Step 3: Verify Your Email
- Check your email inbox for a verification email from OpenWeatherMap
- Click the verification link in the email

### Step 4: Get Your API Key
- Log in to your OpenWeatherMap account
- Go to your [API Keys page](https://home.openweathermap.org/api_keys)
- You'll see a default API key already generated for you
- Copy this API key

### Step 5: Add API Key to Replit
- In your Replit project, click on "Secrets" (lock icon) in the left sidebar
- Click "New Secret"
- Enter the key name: `OPENWEATHER_API_KEY`
- Paste your API key as the value
- Click "Add Secret"

### Important Notes:
- The free tier includes 1,000 API calls per day
- API keys may take a few minutes to activate after creation
- Keep your API key private and never share it publicly

## Example Usage

```
🌤️  Welcome to the Python Weather App!
==================================================

🏙️  Enter city name: London

🔍 Fetching weather data for 'London'...

==================================================
🌍 Weather in London, GB
==================================================
🌡️  Temperature: 15.2°C (Feels like: 14.8°C)
☁️  Condition: Clouds (Broken clouds)
💧 Humidity: 72%
💨 Wind Speed: 3.5 m/s
==================================================
```

## Error Handling

The app handles various errors gracefully:
- Invalid city names
- Network connection issues
- Invalid API keys
- API request timeouts

## Technologies Used

- **Python 3.11**: Programming language
- **requests**: HTTP library for API calls
- **OpenWeatherMap API**: Weather data provider
