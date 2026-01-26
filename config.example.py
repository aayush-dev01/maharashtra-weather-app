
APP_TITLE = "Maharashtra Weather App"
APP_AUTHOR = "Aayush"

# Weather API config
OPENWEATHER_API_KEY = "ENTER_YOUR_API_KEY_HERE"
API_TIMEOUT = 10

# Validate API key
if OPENWEATHER_API_KEY == "YOUR_API_KEY_HERE":
    raise ValueError(
        "Please add your OpenWeather API key in config.py"
    )


MAHARASHTRA_CITIES = [
    "Mumbai",
    "Pune",
    "Nagpur",
    "Nashik",
    "Aurangabad",
    "Thane",
    "Navi Mumbai",
    "Kalyan",
    "Dombivli",
    "Solapur",
    "Kolhapur",
    "Sangli",
    "Satara",
    "Ratnagiri",
    "Sindhudurg",
    "Jalgaon",
    "Dhule",
    "Nanded",
    "Latur",
    "Beed",
    "Akola",
    "Amravati",
    "Yavatmal",
    "Chandrapur",
    "Gadchiroli",
    "Wardha",
    "Bhandara",
    "Gondia",
    "Parbhani",
    "Hingoli",
    "Osmanabad"
]

