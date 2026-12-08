import os
import requests


API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

URL = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"


def fetch_data():
    if not API_KEY:
        print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
        return None

    headers = {
        "Authorization": f"Bearer {API_KEY}"
    }

    all_objects = []
    offset = 0

    while True:
        try:
            response = requests.get(
                f"{URL}&limit=100&offset={offset}",
                headers=headers,
                timeout=10
            )

            if response.status_code != 200:
                print("Error: API returned status code", response.status_code)
                return None

            data = response.json()["data"]

            all_objects.extend(data["objects"])

            if not data.get("meta", {}).get("more"):
                break

            offset += 100

        except requests.exceptions.RequestException:
            print("Error: Could not connect to the API.")
            return None

    return {
        "data": {
            "objects": all_objects
        }
    }


def parse_data(data):
    countries = []

    if not data:
        return countries

    objects = data["data"]["objects"]

    for item in objects:
        names = item.get("names", {})
        capitals = item.get("capitals") or []

        if capitals:
            capital = capitals[0].get("name", "N/A")
        else:
            capital = "N/A"

        country = {
            "name": names.get("common", "N/A"),
            "capital": capital,
            "region": item.get("region", "N/A"),
            "population": item.get("population", 0)
        }

        countries.append(country)

    return countries


def main():
    data = fetch_data()

    if data is None:
        return

    countries = parse_data(data)

    print("Countries loaded:", len(countries))


main()