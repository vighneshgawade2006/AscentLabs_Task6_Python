import requests
city = input("enter city name")
url = url = "https://geocoding-api.open-meteo.com/v1/search?name=" + city
data = requests.get(url).json()

if "results" in data:
    lat = data["results"][0]["latitude"]
    lon = data["results"][0]["longitude"]

    url = url = "https://api.open-meteo.com/v1/forecast?latitude=" + str(lat) + "&longitude=" + str(lon) + "&current=temperature_2m"
    weather = requests.get(url).json()

    print("current temperature", weather["current"]["temperature_2m"], "c")
    print("current weather", weather["current"])