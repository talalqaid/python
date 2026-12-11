# Task 6B: Save and restore the entire nested list.
import pickle

from pathlib import Path

FILENAME = Path(__file__).with_name("bank_accounts.txt")

def read_accounts(filename):
    accounts = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            account_number, balance = line.split(",")
            # Account numbers are identifiers; balances are numeric.
            accounts.append([account_number.strip(), float(balance)])
    return accounts

BINARY_FILE = Path(__file__).with_name("bank.dat")

def pickle_accounts(accounts, filename=BINARY_FILE):
    with open(filename, "wb") as file:
        pickle.dump(accounts, file)

def unpickle_accounts(filename=BINARY_FILE):
    # Only unpickle trusted files, such as the one created here.
    with open(filename, "rb") as file:
        return pickle.load(file)

if __name__ == "__main__":
    original = read_accounts(FILENAME)
    pickle_accounts(original)
    restored = unpickle_accounts()
    print("Restored accounts:")
    for account in restored:
        print(f"{account[0]}: £{account[1]:.2f}")
    print("Restored data matches original:", restored == original)
    assert restored == original
    print("Account number type:", type(restored[0][0]).__name__)
    print("Balance type:", type(restored[0][1]).__name__)
