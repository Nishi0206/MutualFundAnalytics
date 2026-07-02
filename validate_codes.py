import pandas as pd

master = pd.read_csv("data/raw/01_fund_master.csv")
nav = pd.read_csv("data/raw/02_nav_history.csv")

master_codes = set(master["amfi_code"])
nav_codes = set(nav["amfi_code"])
missing_codes = master_codes - nav_codes
print("=" * 60)
print("AMFI CODE VALIDATION")
print("=" * 60)

print(f"Total unique AMFI codes in Fund Master : {len(master_codes)}")
print(f"Total unique AMFI codes in NAV History : {len(nav_codes)}")
print(f"Missing AMFI codes                    : {len(missing_codes)}")

if len(missing_codes) == 0:
    print("\n All AMFI codes in fund_master exist in nav_history.")
else:
    print("\n Missing AMFI Codes:")
    for code in sorted(missing_codes):
        print(code)

print("=" * 60)