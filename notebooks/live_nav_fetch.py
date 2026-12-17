import requests
import pandas as pd
import os

scheme_codes = {
    "SBI Bluechip": 119551,
    "ICICI Bluechip": 120503,
    "Nippon Large Cap": 118632,
    "Axis Bluechip": 119092,
    "Kotak Bluechip": 120841
}

os.makedirs("data/raw", exist_ok=True)

for scheme_name, scheme_code in scheme_codes.items():

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    response = requests.get(url)
    data = response.json()

    nav_data = pd.DataFrame(data["data"])
    nav_data["amfi_code"] = scheme_code

    filename = f"data/raw/{scheme_code}_live_nav.csv"
    nav_data.to_csv(filename, index=False)

    print(f"{scheme_name}: {len(nav_data)} records saved!")

print("All 5 schemes fetched successfully!")