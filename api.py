import requests
import time
def weather_forecast():
    api_key = "71e4ab87f5e4419da8574248252006"
    city = "chennai"

    url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"
    response = requests.get(url)

    weather_info = {}
    weather_info.update({'temperature': response.json()['current']['temp_c']})
    weather_info.update({'feels_like': response.json()['current']['feelslike_c']})
    weather_info.update({'humidity': response.json()['current']['humidity']})

    print(weather_info)

while True:
    weather_forecast()
    time.sleep(10)

print(response.json())
