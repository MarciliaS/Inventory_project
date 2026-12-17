import json
from datetime import datetime, date
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INVENTORY_FILE = BASE_DIR / "inventory.json"

def load_inventory():
    try:
        with open(INVENTORY_FILE, "r") as file:
            inventory = json.load(file)
    except FileNotFoundError:
        print("Inventory file not found.")
        return None
    except json.JSONDecodeError:
        print("Inventory file contains invalid JSON.")
        return None
    else: 
        print("Inventory loaded successfully.")
        return inventory


# print(inventory["R001"]["name"])

def save_inventory(inventory):
    with open(INVENTORY_FILE, "w") as file:
        json.dump(inventory, file, indent=4)
    return "Inventory saved successfully"

# inventory["R001"]["quantity"] = 25

# print(save_inventory(inventory))


# ==================================
# 2. ADD ITEM
# ==================================

def add_item(inventory,item_id, new_item):
    item_id = item_id.upper()
        
    if item_id in inventory:
        return "Item already exists"
    
    inventory[item_id] = new_item
    return "Item added successfully"

# new_reagent = {
#     "name": "Sodium Chloride",
#     "quantity": 10,
#     "unit": "bottles",
#     "expiration": "2027-06-30"
# }

# print(add_item(inventory, "R004", new_reagent))
# print(save_inventory(inventory))


# ==================================
# 3. FIND ITEM
# ==================================
def find_item(inventory, item_id):
    item_id = item_id.upper()
    return inventory.get(item_id, "Item not found")
    
     
# print(find_item(inventory, "R004"))


# ==================================
# 4. Display inventory
# ==================================

def display_inventory(inventory, item_id=None):
    if item_id is not None:
        item_id = item_id.upper()
        item = inventory.get(item_id)
        
        if item is None:
            print("Item not found")
        else:
            print(f"{item_id} - {item["name"]} - {item["quantity"]} - {item["unit"]}")
    else:
        for key, value in inventory.items():
            print(f'{key} - {value["name"]} - {value["quantity"]} {value["unit"]}')

# ==================================
# 5. Update inventory
# ==================================

def update_quantity(inventory,item_id, new_quantity):
    if type(new_quantity) is not int or new_quantity < 0:
        return "Invalid quantity"
    
    item_id = item_id.upper()
    item = inventory.get(item_id)
    
    if item is None:
        return "Item does not existe"
    
    item["quantity"] = new_quantity
    return"Item updated successfully"

# ==================================
# 6. Remove from inventory
# ==================================
def remove_item(inventory, item_id):
    item_id = item_id.upper()
    
    remove_item = inventory.pop(item_id, None)
    
    if remove_item is None:
        return "Item not found"
    
    return "Item removed successfully"

# inventory = load_inventory()

# ==================================
# 6. CHECK LOW STOCK
# ==================================
def check_low_stock(inventory, threshold=5):
    found = False
    
    for item_id, item in inventory.items():
        quantity = item["quantity"]
        
        if quantity < threshold:
            print(f'{item_id} - {item["name"]} - Low Stock: {quantity} {item["unit"]}')
            found = True
        
    if not found:
        print("No low-stock reagents found")
        

# ==================================
# 6. CHECK EXPIRATION DATE
# ==================================       

def check_expiration_date(inventory):
    today= date.today()
    
    for item_id, item in inventory.items():
        try:
            expiration =   item["expiration"]
            expiration_date = datetime.strptime(expiration,"%Y-%m-%d").date()
            
            days_remaining = (expiration_date - today).days
        except ValueError:
            print(f"{item_id} - Invalid expiration date. Use YYYY-MM-DD.")
            continue
            
        if days_remaining < 0:
            status = "Expired"
        elif days_remaining <= 30:
            status = "Expiring Soon"
        else:
            status = "Valid"
        
        print(f'{item_id} - {item["name"]} - {status} ({days_remaining} days)')
        
# ========================================
inventory = load_inventory()
def generate_reagent_id(inventory):
    highest_number = 0
    
    for item_id in inventory:
        number = int(item_id[1:])
        
        if number > highest_number:
            highest_number = number
    
    next_number = highest_number + 1        
    reagent_id = f"R{next_number:03d}"
    return reagent_id
       

# ===== LABORATORY INVENTORY MANAGER =====

def main_menu():
    inventory = load_inventory()
    
    if inventory is None:
        print("Cannot start the inventory manager.")
        return

    while True:
        print("\n===== LABORATORY INVENTORY MANAGER =====")
        print("1. Display inventory")
        print("2. Find a reagent")
        print("3. Add a reagent")
        print("4. Update quantity")
        print("5. Remove a reagent")
        print("6. Check low stock")
        print("7. Save inventory")
        print("8. Check expiration dates")
        print("0. Exit")
    

        choice = input("Choose an option: ").strip()

        if choice == "1":
            while True:
                item_id = input("Enter reagent ID (press Enter for all): "
        ).strip().upper()

                if item_id == "":
                    display_inventory(inventory)
                    break

                elif item_id in inventory:
                    display_inventory(inventory, item_id)
                    break

                else:
                    print("Item not found. Try another ID or press Enter for all.")
        
        elif choice == "2":
            item_id = input("Enter reagent ID: ")
            print(find_item(inventory, item_id))

        elif choice == "3":
            item_id = generate_reagent_id(inventory)
            name = input("Enter reagent name: ")
            unit = input("Enter unit: ")
            expiration = input("Enter expiration date (YYYY-MM-DD): ")

            try:
                quantity = int(input("Enter quantity: "))
            except ValueError:
                print("Invalid quantity. Enter a whole number.")
                continue

            if quantity < 0:
                print("Quantity cannot be negative.")
                continue

            new_item = {
                "name": name,
                "quantity": quantity,
                "unit": unit,
                "expiration": expiration
            }

            print(add_item(inventory, item_id, new_item))

        
        elif choice == "4":
            while True:
                item_id = input("Enter reagent ID: ").strip().upper()

                if item_id in inventory:
                    break

                print("Reagent not found. Try again.")

            while True:
                try:
                    new_quantity = int(input("Enter new quantity: "))

                except ValueError:
                    print("Invalid quantity. Enter a whole number.")
                    continue

                if new_quantity < 0:
                    print("Quantity cannot be negative.")
                    continue

                print(update_quantity(inventory, item_id, new_quantity))
                break


        elif choice == "5":
            item_id = input("Enter reagent ID to remove: ")
            print(remove_item(inventory, item_id))
        
        elif choice == "6":
            print("\n===== LOW STOCK ALERT =====")

            user_input = input("Enter a threshold (press Enter for 5): ").strip()
            try:
                if user_input == "":
                    check_low_stock(inventory)
                else:
                    threshold = int(user_input)
                    if threshold < 0:
                        print("threshold cannot be negative.")
                        continue
                    
                    check_low_stock(inventory, threshold)
                    
            except ValueError:
                print("Invalid threshold. Enter a whole number.")
                continue
            
        elif choice == "7":
            print(save_inventory(inventory))
        
        elif choice == "8":
            check_expiration_date(inventory)

        elif choice == "0":
            print("Exiting program...")
            break

        else:
            print("Invalid option. Choose a number from 1 to 8.")
        
      
main_menu()

