import pandas as pd

def generate_data():
    # Platform transactions
    platform = pd.DataFrame([
        {"id": "T1", "amount": 100.25, "date": "2026-03-30", "type": "payment"},
        {"id": "T2", "amount": 200.10, "date": "2026-03-31", "type": "payment"},
        {"id": "T3", "amount": 50.235, "date": "2026-03-29", "type": "payment"},  # rounding issue
        {"id": "T4", "amount": 75.00, "date": "2026-03-28", "type": "payment"},
        {"id": "T5", "amount": -30.00, "date": "2026-03-27", "type": "refund"}   # refund without original
    ])

    # Bank settlements
    bank = pd.DataFrame([
        {"id": "T1", "amount": 100.25, "date": "2026-04-01"},  # late settlement
        {"id": "T2", "amount": 200.10, "date": "2026-03-31"},
        {"id": "T3", "amount": 50.24, "date": "2026-03-30"},   # rounding difference
        {"id": "T4", "amount": 75.00, "date": "2026-03-28"},
        {"id": "T4", "amount": 75.00, "date": "2026-03-28"}    # duplicate
    ])

    return platform, bank