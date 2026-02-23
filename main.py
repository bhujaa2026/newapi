from fastapi import FastAPI

app = FastAPI()

# This is our API  http://localhost:8000/weather?city=Chennai
@app.get("/weather")
def get_weather(city: str):
    data = {
        "Chennai": "32°C",
        "Delhi": "28°C",
        "Mumbai": "30°C"
        "coimbatore": "-10c"
    }

    return {
        "city": city,
        "temperature": data.get(city, "City not found")
    }
