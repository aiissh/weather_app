import requests

# Your API key
api_key = "0cdfb631d7bf400a61c2555b6252645f"

# Base URL
base_url = "http://api.openweathermap.org/data/2.5/weather?"

# Ask user for city
city = input("Enter city name: ")

# Build full URL
complete_url = f"{base_url}q={city},NG&appid={api_key}&units=metric"

# Send request
response = requests.get(complete_url)
data = response.json()

# Handle errors
if response.status_code == 401:
    print("❌ Invalid API key. Please check your key.")
elif data.get("cod") == "404":
    print("❌ City not found. Try again.")
elif data.get("cod") != 200:
    print(f"⚠️ Error: {data.get('message')}")
else:
    # Extract weather info
    main = data["main"]
    weather = data["weather"][0]
    
    print(f"\n✅ Weather in {city}:")
    print(f"🌡️ Temperature: {main['temp']}°C")
    print(f"💧 Humidity: {main['humidity']}%")
    print(f"🔵 Pressure: {main['pressure']} hPa")
    print(f"☁️ Condition: {weather['main']} - {weather['description']}")
