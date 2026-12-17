
import json
from pathlib import Path


# ==================================
# 1. JSON FILE FUNCTIONS
# ==================================

INVENTORY_FILE = Path(__file__).resolve().parent / "inventory.json"


def load_inventory():
    if not INVENTORY_FILE.exists():
        return {}

    with open(INVENTORY_FILE, "r") as file:
        inventory = json.load(file)

    return inventory


def save_inventory(inventory):
    with open(INVENTORY_FILE, "w") as file:
        json.dump(inventory, file, indent=4)

    return "Inventory saved successfully"


# ==================================
# 2. INVENTORY FUNCTIONS
# ==================================

def add_item(inventory, item_id, new_item):
    item_id = item_id.upper()

    if item_id in inventory:
        return "Item already exists"

    inventory[item_id] = new_item
    return "Item added successfully"


def find_item(inventory, item_id):
    item_id = item_id.upper()
    return inventory.get(item_id, "Item not found")


def display_inventory(inventory, item_id=None):
    if item_id is not None:
        item_id = item_id.upper()
        item = inventory.get(item_id)

        if item is None:
            print("Item not found")
        else:
            print(
                f'{item_id} - {item["name"]} - '
                f'{item["quantity"]} {item["unit"]}'
            )
    else:
        for key, value in inventory.items():
            print(
                f'{key} - {value["name"]} - '
                f'{value["quantity"]} {value["unit"]}'
            )


def update_quantity(inventory, item_id, new_quantity):
    if not isinstance(new_quantity, int) or isinstance(new_quantity, bool):
        return "Invalid quantity"

    if new_quantity < 0:
        return "Invalid quantity"

    item_id = item_id.upper()
    item = inventory.get(item_id)

    if item is None:
        return "Item not found"

    item["quantity"] = new_quantity
    return "Item updated successfully"


def remove_item(inventory, item_id):
    item_id = item_id.upper()

    removed_item = inventory.pop(item_id, None)

    if removed_item is None:
        return "Item not found"

    return "Item removed successfully"


# ==================================
# 3. MAIN PROGRAM
# ==================================

def main():

    # Load previously saved inventory
    inventory = load_inventory()

    # Add sample inventory only if file is missing
    if not INVENTORY_FILE.exists():
        inventory = {
            "R001": {
                "name": "PBS Buffer",
                "quantity": 15,
                "unit": "bottles",
                "expiration": "2026-12-15"
            },
            "R002": {
                "name": "Ethanol",
                "quantity": 8,
                "unit": "liters",
                "expiration": "2027-03-20"
            },
            "R003": {
                "name": "Tris Buffer",
                "quantity": 3,
                "unit": "bottles",
                "expiration": "2026-11-20"
            }
        }

    # Display inventory
    print("CURRENT INVENTORY")
    display_inventory(inventory)

    # Add a new reagent
    new_reagent = {
        "name": "Potassium Chloride",
        "quantity": 5,
        "unit": "bottles",
        "expiration": "2027-08-15"
    }

    print(add_item(inventory, "R007", new_reagent))

    # Update a quantity
    print(update_quantity(inventory, "R001", 18))

    # Find a reagent
    print(find_item(inventory, "R007"))

    # Display one reagent
    display_inventory(inventory, "R001")

    # Save inventory to JSON
    print(save_inventory(inventory))


if __name__ == "__main__":
    main()
