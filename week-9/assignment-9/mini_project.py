import os
import sys
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()

URL = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"


def fetch_countries():
    headers = {
        "Authorization": f"Bearer {API_KEY}"
    }

    countries = []
    offset = 0

    while True:
        try:
            response = requests.get(
                f"{URL}&limit=100&offset={offset}",
                headers=headers,
                timeout=10
            )

        except requests.exceptions.RequestException as error:
            print(f"Could not connect to the API: {error}")
            sys.exit(1)

        if response.status_code != 200:
            print(f"The API returned an error. Status code: {response.status_code}")
            sys.exit(1)

        data = response.json()["data"]

        for item in data["objects"]:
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

        if not data.get("meta", {}).get("more"):
            break

        offset += 100

    return countries


def print_country(country):
    print(
        f"{country['name']} — "
        f"Capital: {country['capital']} | "
        f"Region: {country['region']} | "
        f"Population: {country['population']:,}"
    )


def search_by_name(countries):
    term = input("Search: ").lower()

    matches = []

    for country in countries:
        if term in country["name"].lower():
            matches.append(country)

    if not matches:
        print("No countries found.")
    else:
        for country in matches:
            print_country(country)


def filter_by_region(countries):
    region = input("Region: ").lower()

    matches = []

    for country in countries:
        if country["region"].lower() == region:
            matches.append(country)

    matches.sort(
        key=lambda country: country["population"],
        reverse=True
    )

    if not matches:
        print("No countries found in that region.")
    else:
        for country in matches:
            print_country(country)


def main():
    countries = fetch_countries()

    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")

        choice = input("Choose an option (1-3): ")

        if choice == "1":
            search_by_name(countries)

        elif choice == "2":
            filter_by_region(countries)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Choose 1, 2, or 3.")


main()