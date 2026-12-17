import pandas as pd
import os

folder = "data/raw"

for file in os.listdir(folder):
    if file.endswith(".csv"):
        path = os.path.join(folder, file)
        df = pd.read_csv(path)

        print("\nFILE:", file)
        print("COLUMNS:", df.columns.tolist())

        if "amfi_code" in df.columns:
            print("AMFI CODE FOUND!")