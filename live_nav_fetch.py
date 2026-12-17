import requests
import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
print("NAV folder location:",
       RAW_DIR.resolve())
RAW_DIR.mkdir(parents=True, exist_ok=True)

# Mutual fund scheme codes
schemes = {
    "HDFC_Top_100": "119018",
    "SBI_Bluechip": "119598",
    "ICICI_Bluechip": "120586",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "120465",
    "Kotak_Bluechip": "120152"
}

# Fetch live NAV data
for fund_name, scheme_code in schemes.items():

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    print("\nFetching:", fund_name)
    print("Scheme Code:", scheme_code)
    print("API URL:", url)

    try:
        response = requests.get(url, timeout=30)

        if response.status_code == 200:

            data = response.json()

            print("Fund Name:", data["meta"]["scheme_name"])

            nav_data = pd.DataFrame(data["data"])

            # Save raw NAV data
            file_path = RAW_DIR / f"{fund_name}_NAV.csv"

            nav_data.to_csv(file_path, index=False)

            print("Total NAV Records:", len(nav_data))
            print("Saved:", file_path)

            print("\nFirst 5 NAV Records:")
            print(nav_data.head())

        else:
            print("API request failed:", response.status_code)

    except Exception as e:
        print("Error:", e)

print("\nAll NAV fetching tasks completed!")