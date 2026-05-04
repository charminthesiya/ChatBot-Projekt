#Where is the lecture hall?
#Tell me about the university event
#Where is Braunschweig?
#Where is Ostfalia University?

import json
import urllib.request
from datetime import datetime


API_KEY = "1050d1d4f7fa3e55a5a177e928296cbe"
WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"

LECTURE_HALL_LOCATION = "Ostfalia University, Wolfenbüttel"
LECTURE_HALL_CITY = "Wolfenbuettel"
OSTFALIA_UNIVERSITY = "Wolfenbuettel"
EVENT_NAME = "Special University Event"
EVENT_DATE = "2026-01-10"
EVENT_CITY = "Goslar"

CITIES = ["braunschweig", "goslar", "wolfenbuettel"]

def fetch_json(url):
    with urllib.request.urlopen(url) as response:
        return json.loads(response.read().decode())

def get_current_weather(city):
    url = f"{WEATHER_URL}?q={city}&appid={API_KEY}&units=metric"
    data = fetch_json(url)
    return f"{data['weather'][0]['description']}, {data['main']['temp']}°C"

def chatbot(user_query):
    query = user_query.lower()

    if "lecture hall" in query:
        weather = get_current_weather(LECTURE_HALL_CITY)
        return (
            f"The lecture hall is located at {LECTURE_HALL_LOCATION}. "
            f"The current weather there is {weather}."
        )

    if "ostfalia university" in query:
        weather = get_current_weather(OSTFALIA_UNIVERSITY)
        return (
            f"Ostfalia University is located in {OSTFALIA_UNIVERSITY}. "
            f"The current weather there is {weather}."
        )

    if "event" in query:
        weather = get_current_weather(EVENT_CITY)
        return (
            f"The {EVENT_NAME} will be organized on {EVENT_DATE} in {EVENT_CITY}. "
            f"The current weather there is {weather}. "
            f"(Note: Exact weather for future dates is not available yet.)"
        )

    for city in CITIES:
        if city in query:
            weather = get_current_weather(city)
            return (
                f"{city.title()} is a city in Germany. "
                f"The current weather there is {weather}."
            )

    return (
        "I cannot give you this answer, but I can help you with:\n"
        "- Lecture hall locations\n"
        "- University events\n"
        "- City locations\n"
        "- Ostfalia University"
    )


if __name__ == "__main__":
    print("Chatbot: Hello! How can I help you?")

    while True:
        user_input = input("User: ")

        if user_input.lower() == "bye":
            print("Chatbot: Goodbye!")
            break

        print("Chatbot:", chatbot(user_input))
