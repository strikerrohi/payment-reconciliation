from data_generator import generate_data

platform, bank = generate_data()

def test_data_loaded():
    assert len(platform) > 0
    assert len(bank) > 0

def test_duplicates():
    duplicates = bank[bank.duplicated(subset=["id"], keep=False)]
    assert len(duplicates) > 0

def test_refund():
    refunds = platform[platform['amount'] < 0]
    assert len(refunds) > 0

print("All tests passed!")