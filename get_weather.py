import requests

# example request with an api key (used in url)
api_key = "9be887ddf1f7173079381a7f0cc24359"
city = "Edmonton"
url = "https://api.openweathermap.org/geo/1.0/direct"
params = {
    "q": city,
    "limit": 1,
    "appid": api_key
}

response = requests.get(url, params=params)
locations = response.json()
# print(locations)
if response.status_code == 200 and locations:
    lat = locations[0]["lat"]
    lon = locations[0]["lon"]

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "lat": lat,
        "lon": lon,
        "appid": api_key
    }
    response = requests.get(url, params=params)
    locations = response.json()