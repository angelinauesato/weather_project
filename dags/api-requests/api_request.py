import requests
api_key = "__ADD_API_KEY_HERE"
api_url = f"https://api.weatherstack.com/current?access_key={api_key}&query=Calgary"
def fetch_data():
    print("Fetching weather data from Weatherstack API...")
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        print("API response received successfully.")
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        raise

#fetch_data()

def moch_fetch_data():
    return {'request': {'type': 'City', 'query': 'Calgary, Canada', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'Calgary', 'country': 'Canada', 'region': 'Alberta', 'lat': '51.083', 'lon': '-114.083', 'timezone_id': 'America/Edmonton', 'localtime': '2025-12-10 12:08', 'localtime_epoch': 1765368480, 'utc_offset': '-7.0'}, 'current': {'observation_time': '07:08 PM', 'temperature': 4, 'weather_code': 116, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0002_sunny_intervals.png'], 'weather_descriptions': ['Partly cloudy'], 'astro': {'sunrise': '08:29 AM', 'sunset': '04:29 PM', 'moonrise': '11:38 PM', 'moonset': '12:39 PM', 'moon_phase': 'Waning Gibbous', 'moon_illumination': 69}, 'air_quality': {'co': '421.85', 'no2': '53.85', 'o3': '25', 'so2': '7.15', 'pm2_5': '11.15', 'pm10': '11.35', 'us-epa-index': '1', 'gb-defra-index': '1'}, 'wind_speed': 8, 'wind_degree': 301, 'wind_dir': 'WNW', 'pressure': 1000, 'precip': 0, 'humidity': 56, 'cloudcover': 75, 'feelslike': 2, 'uv_index': 1, 'visibility': 14, 'is_day': 'yes'}}
