# Weather App

A command-line weather app built in Python that fetches live weather data from the OpenWeatherMap API.

## Features

- Look up current weather for any city
- Displays temperature (in Celsius), and weather description
- Handles invalid city names gracefully instead of crashing
- Check multiple cities in one session
- API key is kept secure using environment variables (not exposed in the code)

## How to run

1. Make sure you have Python installed
2. Clone this repo or download the files
3. Install dependencies:

```
pip install requests python-dotenv
```

4. Create a `.env` file in the project folder with your own OpenWeatherMap API key:

```
API_KEY=your_api_key_here
```

5. Run:

```
python weather.py
```

6. Enter a city name when prompted

## What I learned

Working with external APIs, error handling with status codes, keeping API keys secure with .env and with .gitignore

## Possible future improvements

- Show additional details like humidity and wind speed
- Let the user choose between Celsius and Fahrenheit
- Add a 5-day forecast
