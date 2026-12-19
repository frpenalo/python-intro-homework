import os
import csv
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

    return all_objects


def clean_data(raw_countries):
    cleaned_countries = []

    for item in raw_countries:
        names = item.get("names", {})
        name = names.get("common")

        # Skip records without a country name
        if not name:
            continue

        capitals = item.get("capitals") or []

        if capitals:
            capital = capitals[0].get("name", "N/A")
        else:
            capital = "N/A"

        region = item.get("region")

        if not region:
            region = "N/A"

        population = item.get("population", 0)

        try:
            population = int(population)
        except (ValueError, TypeError):
            continue

        # Skip invalid population values
        if population < 0:
            continue

        country = {
            "name": name,
            "capital": capital,
            "region": region,
            "population": population
        }

        cleaned_countries.append(country)

    return cleaned_countries


def export_to_csv(countries, filename):
    fieldnames = [
        "name",
        "capital",
        "region",
        "population"
    ]

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        for country in countries:
            writer.writerow(country)


def print_country(country):
    print(
        f'{country["name"]} — '
        f'Capital: {country["capital"]} | '
        f'Region: {country["region"]} | '
        f'Population: {country["population"]:,}'
    )


def search_by_name(countries):
    search = input("Enter a country name: ").strip().lower()

    if search == "":
        print("Please enter a country name.")
        return

    matches = []

    for country in countries:
        if search in country["name"].lower():
            matches.append(country)

    if not matches:
        print("No countries found.")
        return

    for country in matches:
        print_country(country)


def filter_by_region(countries):
    region = input("Enter a region: ").strip().lower()

    if region == "":
        print("Please enter a region.")
        return

    matches = []

    for country in countries:
        if country["region"].lower() == region:
            matches.append(country)

    if not matches:
        print("No countries found in that region.")
        return

    matches.sort(
        key=lambda country: country["population"],
        reverse=True
    )

    for country in matches:
        print_country(country)


def main():
    raw_data = fetch_data()

    if raw_data is None:
        return

    countries = clean_data(raw_data)

    export_to_csv(
        countries,
        "cleaned_countries.csv"
    )

    print("Countries cleaned:", len(countries))
    print("Clean data exported to cleaned_countries.csv")

    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by country name")
        print("2. Filter by region")
        print("3. Quit")

        choice = input(
            "Choose an option (1-3): "
        ).strip()

        if choice == "1":
            search_by_name(countries)

        elif choice == "2":
            filter_by_region(countries)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print(
                "Invalid option. "
                "Please choose 1, 2, or 3."
            )


main()