import pandas as pd

print("Cleaning NAV History Dataset...")

nav = pd.read_csv("data/raw/02_nav_history.csv")

print("Rows before cleaning:", len(nav))

nav["date"] = pd.to_datetime(nav["date"])

nav = nav.sort_values(["amfi_code", "date"])

nav = nav.drop_duplicates()

nav["nav"] = nav.groupby("amfi_code")["nav"].ffill()

nav = nav[nav["nav"] > 0]

print("Rows after cleaning:", len(nav))

nav.to_csv("data/processed/02_nav_history.csv", index=False)

print("NAV History cleaned successfully!")


# Cleaning Investor Transactions Dataset

print("\nCleaning Investor Transactions Dataset...")

txn = pd.read_csv("data/raw/08_investor_transactions.csv")

print("Rows before cleaning:", len(txn))

txn["transaction_date"] = pd.to_datetime(txn["transaction_date"], errors="coerce")

txn["transaction_type"] = txn["transaction_type"].str.strip().str.title()

txn["transaction_type"] = txn["transaction_type"].replace({
    "Sip": "SIP",
    "Lump Sum": "Lumpsum",
    "Lumpsum": "Lumpsum",
    "Redemption": "Redemption"
})

valid_types = ["SIP", "Lumpsum", "Redemption"]
txn = txn[txn["transaction_type"].isin(valid_types)]

txn = txn[txn["amount_inr"] > 0]

txn["kyc_status"] = txn["kyc_status"].str.strip().str.upper()

valid_kyc = ["YES", "NO", "PENDING"]
txn = txn[txn["kyc_status"].isin(valid_kyc)]

txn = txn.drop_duplicates()

print("Rows after cleaning:", len(txn))

txn.to_csv("data/processed/08_investor_transactions.csv", index=False)

print("Investor Transactions cleaned successfully!")

# Cleaning Scheme Performance Dataset

print("\nCleaning Scheme Performance Dataset...")

perf = pd.read_csv("data/raw/07_scheme_performance.csv")

print("Rows before cleaning:", len(perf))

return_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct"
]

for col in return_columns:
    perf[col] = pd.to_numeric(perf[col], errors="coerce")

perf = perf.dropna(subset=return_columns)

perf = perf[
    (perf["expense_ratio_pct"] >= 0.1) &
    (perf["expense_ratio_pct"] <= 2.5)
]

perf = perf.drop_duplicates()

print("Rows after cleaning:", len(perf))

perf.to_csv("data/processed/07_scheme_performance.csv", index=False)

print("Scheme Performance cleaned successfully!")

# Clean Remaining Datasets

datasets = [
    "01_fund_master.csv",
    "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv"
]

for file in datasets:
    print(f"\nCleaning {file}...")

    df = pd.read_csv(f"data/raw/{file}")

    df = df.drop_duplicates()

    df.to_csv(f"data/processed/{file}", index=False)

    print(f"{file} cleaned successfully!")