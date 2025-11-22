"""
SmartCart - simple grocery list and price estimator.

User enters grocery items and quantities.
Program looks up estimated prices from a built-in catalog.
If an item is unknown, user can enter a custom price.
At the end, a summary "receipt" and estimated total are displayed.
"""
def build_price_catalog():
    """Return a starter price catalog of common grocery items."""
    price_catalog = {
        "chicken breast": 6.49,
        "ground beef": 5.99,
        "salmon": 9.99,
        "rice": 2.49,
        "white rice": 2.49,
        "shredded cheese": 3.99,
        "mozzarella": 3.99,
        "cream cheese": 2.49,
        "tortillas": 2.99,
        "bread": 2.49,
        "bagels": 3.49,
        "eggs": 3.29,
        "milk": 3.19,
        "salsa": 3.49,
        "chips": 3.99,
        "lime chips": 4.29,
        "fritos": 3.99,
        "brownie mix": 2.99,
        "salad kit": 4.99,
        "heavy cream": 4.29
    }
    return price_catalog

def prompt_for_items():
    """Ask the user to enter grocery items. Returns a list of item names."""
    print("\nStart entering grocery items. Type 'done' when finished.\n")

    items = []

    while True:
        item = input("Item name (or 'done' to stop): ").strip()

        if item.lower() == "done":
            break

        if item == "":
            print("Please enter a valid item name.")
            continue

        quantity = get_quantity(item)
        items.append({"name": item, "qty": quantity})
        print(f"Added {quantity} x {item}")


    return items

def get_quantity(item_name):
    """Ask the user how many of an item they want. Defaults to 1."""
    while True:
        qty_input = input(f"How many '{item_name}'? (default 1): ").strip()

        if qty_input == "":
            return 1

        try:
            qty = float(qty_input)
            if qty <= 0:
                print("Quantity must be greater than zero.")
                continue
            return qty
        except ValueError:
            print("Please enter a valid number.")

def get_price_for_item(item_name, price_catalog):
    """Return the unit price of an item if it exists in the catalog."""
    key = item_name.lower()
    return price_catalog.get(key, None)

def calculate_total(grocery_items, price_catalog):
    """Calculate the total estimated cost based on items and quantities."""
    total = 0

    for item in grocery_items:
        name = item["name"].lower()
        qty = item["qty"]
        price = price_catalog.get(name)

        if price is not None:
            total += price * qty
        else:
            print(f"No price found for '{name}'. Skipping for now.")

    return total

def main():
    print("Welcome to SmartCart – your grocery budget estimator.")
    print("Start entering items to build your grocery list.")

    # load price catalog
    price_catalog = build_price_catalog()
    print(f"Loaded {len(price_catalog)} grocery items into the price catalog.")

    # collect grocery items
    grocery_items = prompt_for_items()

    print("\nYou entered the following items:")
    for item in grocery_items:
        print(f"{item['qty']} x {item['name']}")
    total_cost = calculate_total(grocery_items, price_catalog)
    print(f"\nEstimated Total Cost: ${total_cost:.2f}")
    input("\nPress Enter to exit SmartCart...")
    
if __name__ == "__main__":
    main()