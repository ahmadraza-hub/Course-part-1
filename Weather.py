import requests, json
api_key = "29e4abf3a8442a4763e29a38238b4540"
url = "https://api.openweathermap.org/data/2.5/weather?q="
city = input("Enter city name: ")
complete_url = url + city + "&appid=" + api_key
response = requests.get(complete_url)
data = response.json()
 
# Temperature from API is in Kelvin, convert to Celsius
temp_kelvin = data["main"]["temp"]
temp_celsius = temp_kelvin - 273.15
print(f"Current temperature in {city}: {temp_celsius:.2f}°C")