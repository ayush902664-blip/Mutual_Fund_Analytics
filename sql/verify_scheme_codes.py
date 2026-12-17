import requests

funds = [
    "HDFC Large Cap",
    "SBI Large Cap",
    "ICICI Prudential Large Cap",
    "Nippon India Large Cap",
    "Axis Large Cap",
    "Kotak Large Cap"
]

url = "https://api.mfapi.in/mf/search"

for fund in funds:
    print("\n" + "=" * 50)
    print("SEARCHING:", fund)
    print("=" * 50)

    try:
        response = requests.get(url, params={"q": fund}, timeout=15)
        response.raise_for_status()

        schemes = response.json()
        found = False

        for scheme in schemes:
            name = scheme.get("schemeName", "")

            if "Direct Plan" in name and "Growth" in name:
                print(scheme.get("schemeCode"), "-", name)
                found = True

        if not found:
            print("No matching Direct Growth scheme found.")

    except requests.RequestException as error:
        print("API Error:", error)

print("\nScheme verification completed!")