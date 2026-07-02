import pandas as pd

fund = pd.read_csv("data/raw/01_fund_master.csv")

print("Columns")
print(fund.columns)

print("\nUnique Fund Houses")
print(fund["fund_house"].unique())

print("\nUnique Categories")
print(fund["category"].unique())

print("\nUnique Sub Categories")
print(fund["sub_category"].unique())

print("\nRisk Categories")
print(fund["risk_category"].unique())

print("\nSEBI Category Codes")
print(fund["sebi_category_code"].unique())