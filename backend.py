import requests
from geopy.geocoders import Nominatim


def get_coordinates(city, country):
    

    geolocator = Nominatim(user_agent="my_app")
    location = geolocator.geocode(f"{city}, {country}")

    print(location.latitude)   # 33.5651
    print(location.longitude)  # 73.0169

    return (location.latitude, location.longitude)



url = "https://api.open-meteo.com/v1/forecast"
city = input("Please give your current city\n")
country = input("Please give your current country\n")

result = get_coordinates(city, country)




params = {
    "latitude": result[0],
    "longitude": result[1],
    "current_weather": True
}
response = requests.get(url, params=params)
print(response.json())