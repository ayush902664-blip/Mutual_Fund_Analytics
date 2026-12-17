import pandas as pd
import os

folder_path = "data/raw"

csv_files = [
    f for f in os.listdir(folder_path)
    if f.lower().endswith(".csv")
]

print("Total CSV files:", len(csv_files))

for file in csv_files:

    path = os.path.join(folder_path, file)

    df = pd.read_csv(path)

    print("\n-------------------------")
    print("File:", file)

    print("Shape:", df.shape)

    print("Data Types:")
    print(df.dtypes)

    print("First 5 Rows:")
    print(df.head())

    print("Missing Values:")
    print(df.isnull().sum())
    print("Duplicates:", df.duplicated().sum())

# FUND MASTER EXPLORATION

import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

files = list(RAW_DIR.glob("*.csv"))

for file in files:

    df = pd.read_csv(file)

    print("\n======================")
    print("FILE:", file.name)
    print("COLUMNS:", df.columns.tolist())

    for col in ["fund_house", "scheme_category",
                "scheme_sub_category", "risk_grade"]:

        if col in df.columns:
            print("\n", col)
            print(df[col].unique())

            import pandas as pd
import glob
import os

files = glob.glob("data/raw/*.csv")

for file in files:

    df = pd.read_csv(file)

    # Standardize column names
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    if "fund_house" in df.columns:

        print("\n========================")
        print("FUND MASTER FOUND")
        print("FILE:", os.path.basename(file))

        print("\nAvailable Columns:")
        print(df.columns.tolist())

        columns_to_check = [
    "fund_house",
    "category",
    "risk_grade",
    "plan"
]

        for col in columns_to_check:

            if col in df.columns:
                print("\n", col)
                print(df[col].dropna().unique())

            else:
                print("\nColumn not found:", col)

        print("\nFirst 5 Records:")
        print(df.head())

        # AMFI CODE VALIDATION

import glob
import os

raw_folder = "data/raw"

fund_file = glob.glob(raw_folder + "/*fund_master*.csv")
nav_file = glob.glob(raw_folder + "/*nav_history*.csv")

if fund_file and nav_file:

    fund_df = pd.read_csv(fund_file[0])
    nav_df = pd.read_csv(nav_file[0])

    fund_codes = set(fund_df["amfi_code"].dropna().astype(str))
    nav_codes = set(nav_df["amfi_code"].dropna().astype(str))

    missing_codes = fund_codes - nav_codes

    print("\nAMFI CODE VALIDATION")
    print("Total Fund Codes:", len(fund_codes))
    print("Total NAV Codes:", len(nav_codes))
    print("Missing Codes:", len(missing_codes))

    print("Missing AMFI Codes:", missing_codes)

else:
    print("Fund Master or NAV History file not found!")