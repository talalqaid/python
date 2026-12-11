# Task 5: Small-store inventory using a dictionary.
def add_product(inventory, product, quantity):
    if not product or quantity <= 0:
        return False
    inventory[product] = inventory.get(product, 0) + quantity
    return True

def sell_product(inventory, product, quantity):
    if quantity <= 0:
        print("Quantity must be positive.")
    elif product not in inventory:
        print("Unknown product.")
    elif quantity > inventory[product]:
        print("Insufficient stock.")
    else:
        inventory[product] -= quantity
        return True
    return False

def display_inventory(inventory):
    if not inventory:
        print("Inventory is empty.")
    for product, quantity in inventory.items():
        print(f"{product}: {quantity}")

def main():
    inventory = {}
    while True:
        print("\n1. Add product\n2. Sell product\n3. Display inventory\n4. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "4":
            break
        elif choice == "3":
            display_inventory(inventory)
        elif choice in ("1", "2"):
            product = input("Product name: ").strip().lower()
            try:
                quantity = int(input("Quantity: "))
            except ValueError:
                print("Enter a whole number.")
                continue
            if choice == "1":
                if add_product(inventory, product, quantity):
                    print("Stock added.")
                else:
                    print("Enter a product and positive quantity.")
            else:
                if sell_product(inventory, product, quantity):
                    print("Sale completed.")
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
