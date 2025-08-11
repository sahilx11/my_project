import requests

POSITIONSTACK_KEY = "049ecbee7dbf367366eeb62d63dec9b4"

GEO_URL = "http://api.positionstack.com/v1/forward"   # free tier = HTTP
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

def get_country_coords(country_name: str):
    # 1) Build query params the API expects
    params = {
        "access_key": POSITIONSTACK_KEY,
        "query": country_name,
        "limit": 5,  # get a few; we’ll choose the best
    }
    # 2) Make request + basic safety (timeout + HTTP error)
    r = requests.get(GEO_URL, params=params, timeout=10)
    r.raise_for_status()
    data = r.json()

    # 3) Extract list of matches from JSON
    results = data.get("data") or []
    if not results:
        return None

    # 4) Prefer “type == country”; else take first
    country_hits = [x for x in results if x.get("type") == "country"]
    top = country_hits[0] if country_hits else results[0]

    lat = top.get("latitude")
    lon = top.get("longitude")
    label_parts = [top.get("name"), top.get("region"), top.get("country")]
    label = ", ".join([p for p in label_parts if p])

    if lat is None or lon is None:
        return None
    return lat, lon, label

def get_current_weather(lat: float, lon: float):
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": "true",  # tell API to include the live section
        "timezone": "auto",
    }
    r = requests.get(WEATHER_URL, params=params, timeout=10)
    r.raise_for_status()
    return r.json().get("current_weather", {})

def main():
    country = input("Enter a country name: ").strip()
    if not country:
        print("Please type a country name.")
        return

    try:
        coords = get_country_coords(country)
        if not coords:
            print("Sorry, I couldn’t find that country.")
            return

        lat, lon, label = coords
        current = get_current_weather(lat, lon)
        if not current:
            print("Couldn’t fetch current weather. Try another country.")
            return

        temp = current.get("temperature")  # °C
        wind = current.get("windspeed")    # km/h
        when = current.get("time")

        print(f"\n📍 {label}  (lat {lat}, lon {lon})")
        print(f"🌡️ Temperature: {temp}°C")
        print(f"💨 Wind: {wind} km/h")
        print(f"🕒 Time: {when}")

    except requests.exceptions.RequestException as e:
        print("\nNetwork/API error:")
        print("• Check internet / VPN / firewall")
        print("• Make sure your PositionStack key is correct")
        print("• If HTTP is blocked, try another network or upgrade PositionStack to HTTPS")
        print(f"\nDetails: {e}")

if __name__ == "__main__":
    main()
