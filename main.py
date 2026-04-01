import pandas as pd
from data_generator import generate_data

platform, bank = generate_data()

report = []

# Convert dates
platform['date'] = pd.to_datetime(platform['date'])
bank['date'] = pd.to_datetime(bank['date'])

# 1. Missing settlements
merged = pd.merge(platform, bank, on="id", how="left", suffixes=("_plat", "_bank"))

missing = merged[merged['amount_bank'].isna()]
for _, row in missing.iterrows():
    report.append(f"Missing Settlement: {row['id']}")

# 2. Late settlements
late = merged[(merged['date_bank'] > pd.Timestamp("2026-03-31"))]
for _, row in late.iterrows():
    report.append(f"Late Settlement: {row['id']}")

# 3. Rounding differences
rounding = merged[abs(merged['amount_plat'] - merged['amount_bank']) > 0.01]
for _, row in rounding.iterrows():
    report.append(f"Rounding Issue: {row['id']}")

# 4. Duplicates in bank
duplicates = bank[bank.duplicated(subset=["id"], keep=False)]
for _, row in duplicates.iterrows():
    report.append(f"Duplicate in Bank: {row['id']}")

# 5. Refund without original
refunds = platform[platform['amount'] < 0]
for _, row in refunds.iterrows():
    if row['id'] not in platform[platform['amount'] > 0]['id'].values:
        report.append(f"Invalid Refund: {row['id']}")

# Print report
print("\n=== RECONCILIATION REPORT ===")
for r in set(report):
    print(r)