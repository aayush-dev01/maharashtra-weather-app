from datetime import datetime

def get_current_timestamp():
    return datetime.now().strftime("%d %b %Y | %H:%M:%S")

def format_weather(data):
    if not data:
        return "Weather data is temporarily unavailable"
    return f"{data['temp']}°C | Feels {data['feels']}°C | {data['desc']}"

