import pandas as pd
import os

# Folder containing CSV files
data_folder = "data/raw"

# Load and inspect all CSV files
for file in os.listdir(data_folder):
    if file.endswith(".csv"):
        file_path = os.path.join(data_folder, file)

        print("\n" + "=" * 50)
        print("FILE:", file)

        df = pd.read_csv(file_path)

        print("\nShape:")
        print(df.shape)

        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())
        # Explore Fund Master
fund_master = pd.read_csv(
    "data/raw/1788499983024-b042c300-01_fund_master.csv"
)

print("\nUnique Fund Houses:")
print(fund_master["fund_house"].unique())

print("\nTotal Fund Houses:")
print(fund_master["fund_house"].nunique())
print("\nUnique Categories:")
print(fund_master["category"].unique())

print("\nUnique Sub-Categories:")
print(fund_master["sub_category"].unique())
print("\nUnique Risk Categories:")
print(fund_master["risk_category"].unique())
# Validate AMFI Codes

nav_history = pd.read_csv(
    "data/raw/1788499983331-4389156d-02_nav_history.csv"
)

fund_codes = set(fund_master["amfi_code"])
nav_codes = set(nav_history["amfi_code"])

missing_codes = fund_codes - nav_codes

print("\nAMFI Code Validation:")
print("Total Fund Codes:", len(fund_codes))
print("Missing Codes:", missing_codes)
print("Validation Passed:", len(missing_codes) == 0)
# Data Quality Summary

print("\n========== DATA QUALITY SUMMARY ==========")

print("Total Funds:", len(fund_master))
print("Total NAV Records:", len(nav_history))
print("Missing AMFI Codes:", len(missing_codes))

print("Duplicate Fund Codes:", fund_master["amfi_code"].duplicated().sum())
print("Duplicate NAV Records:", nav_history.duplicated().sum())

print("Missing Values in Fund Master:")
print(fund_master.isnull().sum())
# Save Data Quality Report

report = f"""
MUTUAL FUND ANALYTICS - DATA QUALITY REPORT

Total Funds: {len(fund_master)}
Total NAV Records: {len(nav_history)}
Missing AMFI Codes: {len(missing_codes)}
Duplicate Fund Codes: {fund_master["amfi_code"].duplicated().sum()}
Duplicate NAV Records: {nav_history.duplicated().sum()}
Missing Values in Fund Master: {fund_master.isnull().sum().sum()}

AMFI Validation Passed: {len(missing_codes) == 0}
"""

with open("reports/data_quality_report.txt", "w") as file:
    file.write(report)

print("\nData quality report saved successfully!")