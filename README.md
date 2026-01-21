# Maharashtra Weather App 🌦️

This is a desktop weather application that I built using Python.  
The app shows **real-time weather information for cities across Maharashtra** using data from OpenWeatherMap, along with a clean UI and dynamic background images that change based on the current weather.

I focused on keeping the project simple, well-structured, and easy to understand while still looking presentable.

---
## Screenshots

### Main Dashboard
![Maharashtra Weather App – Main View](screenshots/app1.png)

### Weather State Example
![Maharashtra Weather App – Weather View](screenshots/app2.png)

## What this project does

- Shows current temperature and weather condition  
- Displays “feels like” temperature  
- Changes background image based on weather (clear, rain, clouds, fog, etc.)  
- Allows selecting Maharashtra cities using a dropdown or manual input  
- Fetches real-time data from OpenWeatherMap  
- Runs as a desktop application using Tkinter  

---

## How to run the project

### 1. Clone the repository
```bash
git clone <your-repo-link>
cd Weather-App
```
### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Add your OpenWeatherMap API key
Open `config.py` and replace:
```bash
OPENWEATHER_API_KEY = "YOUR_API_KEY_HERE"
```
You can generate a free API key from:
https://openweathermap.org/api

### 4. Run the application
```bash
python main.py
```

## Technologies used

- Python 3
- Tkinter for the user interface
- Pillow (PIL) for image handling
- OpenWeatherMap API for weather data
- Threading for smoother UI updates

## Notes

A valid API key is required to fetch weather data

Without an API key, the app will run but weather data will not load

Background images are stored locally inside the assets/ folder

## Author

Built by Aayush

Weather data provided by OpenWeatherMap



