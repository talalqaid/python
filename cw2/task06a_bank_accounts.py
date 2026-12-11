# Task 6A: Read and search a two-dimensional list.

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

def find_balance(accounts, account_number):
    for account in accounts:
        if account[0] == account_number:
            return account[1]
    return None

def main():
    accounts = read_accounts(FILENAME)
    while True:
        account_number = input("Enter an account number (or q to quit): ").strip()
        if account_number.lower() == "q":
            break
        balance = find_balance(accounts, account_number)
        # None means absent; a balance of 0 is still a valid result.
        if balance is not None:
            print(f"Account {account_number} found.")
            print(f"Balance: £{balance:.2f}")
            break
        print("Invalid account number. Please try again.")

if __name__ == "__main__":
    main()
