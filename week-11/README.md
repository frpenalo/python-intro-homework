 Country Explorer CLI

API
This project uses the REST Countries API.

Description
Country Explorer is a command-line tool that lets the user:
- Search for a country by name
- Filter countries by region
- View the capital, region, and population
- Export cleaned country data to a CSV file
- 

Installation

pip install -r requirements.txt

 Run

bash
python main.py

Extension Track

I chose **Option B — Data Cleaning**.

Data Cleaning Decisions

The program cleans these fields:
- `name`
- `capital`
- `region`
- `population`

If a country has no name, the record is skipped.

If the capital or region is missing, the program uses `"N/A"`.

Population is converted to an integer. Invalid or negative population values are skipped.

The cleaned data is exported to:
cleaned_countries.csv

Video Demo
https://www.loom.com/share/135c9141f1cb432dae76793a650b948e
