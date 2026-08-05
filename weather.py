import requests
from dotenv import load_dotenv # only importing one thing from dotenv
import os

load_dotenv() # finds .env file and reads it... it quietly loads each line in the .env file into something called environment variables 
              # — think of these as temporary values Python can access, without them being hardcoded anywhere in your actual weather.py file

api_key = os.getenv("API_KEY") # this is the retrieval step
            # asks: "hey, is there an environment variable called API_KEY?"
            #  — and since load_dotenv() just loaded it from your .env file, the answer is yes, and it hands back the actual key value.

while True:
    city = input("Enter your city: ")

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

    response = requests.get(url) #this is the actual internet request: your program reaches out to that URL, just like a browser would, and waits for a response
    data = response.json() # converts raw json text into python dictionary values

    if response.status_code == 200:
        temp = data["main"]["temp"]
        description = data["weather"][0]["description"]
        celsius = round(temp - 273.15, 1)
        print(f"Weather in {city}: {description}, {celsius}°C")
    else:
        print("City not found. Please check the spelling and try again.")

    again = input("Check another city? (y/n): ")

    if again == "n":
        break
