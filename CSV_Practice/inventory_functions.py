"""
Laboratory Inventory Processing Module

Provides reusable functions for loading, exporting,
validating, searching, sorting, and displaying
laboratory reagent inventory data.

Author: Marcilia Alves
"""

import csv
import json


# ================ LOAD INVENTORY ==============
def load_inventory_json(filename):
    """Load laboratory inventory from a JSON file."""
    try:
        with open(filename, "r") as file:
            inventory = json.load(file)
    except FileNotFoundError:
        print(f"File not found: {filename}")
        return None
    
    except json.JSONDecodeError:
        print("Invalid JSON file.")
        return None
    
    except OSError as error:
        print(f"Unable to read file: {error}")
        return None
        
    return inventory

# ================ EXPORT INVENTORY ==============
def export_inventory_csv(inventory, filename):
    """Export a nested inventory dictionary to a CSV file."""

    try:
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            
            writer.writerow(["ID", "Reagent", "Quantity", "Unit", "Expiration"])
            
            for item_id, item in inventory.items():
                writer.writerow([
                    item_id,
                    item["name"],
                    item["quantity"],
                    item["unit"],
                    item["expiration"]
                ])
        
    except PermissionError:
        print("Permission denied.")
        return False

    except OSError as error:
        print(f"Unable to export inventory: {error}")
        return False

    else:
        print("Inventory exported successfully.")
        return True
    
# ================ CHECK STOCK INVENTORY ==============
def check_low_stock(inventory, threshold=10):
    low_stock_count = 0
    
    for item_id, item in inventory.items():
        
        quantity = item["quantity"]      
        
        if quantity <= threshold:
            print(f"{item_id} - {item['name']} - "
                  f"{quantity} {item['unit']}")

            low_stock_count += 1
                
    print(f"Total low-stock reagents: {low_stock_count}")
    
# ================ COUNT INVENTORY ==============
def count_inventory_items(inventory):
    
    total = len(inventory)
    return total

# ================ VALIDATE CSV QUANTITIES ==============

def validate_csv_quantities(filename, verbose=True):
    
    with open(filename, "r", newline="") as file:
        data = csv.DictReader(file)
        valid_records = []
        
        valid = 0
        negative_quantities = 0
        invalid_quantities = 0
        total_records = 0
        missing_quantities = 0
        missing_ids = 0
        missing_names = 0
        
        for row in data:
            total_records += 1
            reagent_id = (row["ID"])
            
            if reagent_id == "":
                if verbose:
                    print("Missing Reagent ID")
                missing_ids += 1
                continue
            
            elif row["Reagent"] == "":
                if verbose:
                    print(f"{reagent_id}: Missing name")
                missing_names += 1
                continue
                
            elif row["Quantity"] == "":
                if verbose:
                    print(f"{reagent_id}: Missing quantity")
                
                missing_quantities += 1
                continue        
            
            try:
                quantity = int(row["Quantity"])
                
            except ValueError:
                if verbose:
                    print(f"{reagent_id}: Invalid quantity.")
                
                invalid_quantities += 1
                continue

            if quantity < 0:
                if verbose:
                    print(f"{reagent_id}: Quantity cannot be negative.")
                negative_quantities += 1
            else:
                valid_records.append(row)
                
                if verbose:
                    print(f"{reagent_id}: Valid")
                valid += 1
        
        
        counts_match = (
            valid
            + negative_quantities
            + invalid_quantities
            + missing_quantities
            + missing_ids
            + missing_names
        ) == total_records
        if verbose:
            print(f"All records accounted for: {counts_match}") 
                    
            print("\nValidation Summary")
            print(f"Valid quantities: {valid}")
            print(f"Negative quantities: {negative_quantities}")
            print(f"Invalid quantities: {invalid_quantities}")
            print(f"Missing quantities: {missing_quantities}")
            print(f"Missing ID: {missing_ids}")
            print(f"Missing names: {missing_names}")
            print(f"Total records: {total_records}")
        
        
    return valid_records

# ================ IMPORT INVENTORY ==============
def import_inventory_csv(filename, verbose=True):
    inventory = {}
    
    valid_records = validate_csv_quantities(filename,verbose=verbose)
       
           
    for row in valid_records:
        reagent_id = row["ID"]
        
        
        inventory[reagent_id] = {
            "name":row["Reagent"],
            "quantity": int(row["Quantity"]),
            "unit": row["Unit"],
            "expiration":row["Expiration"]
        }
        
    return inventory 

# ================ SEARCH BY NAME ==============

def search_by_name(inventory):
    
    search_term = input("Enter reagent name: ").strip()
    
    if search_term == "":
        print("Search term cannot be empty")
        return
        
    counter = 0
    
    for item_id, item in inventory.items():
        name = item["name"]
        quantity = item["quantity"]
        unit = item["unit"]
        
        match = search_term.lower() in name.lower()
        

        if match:
            print(f"{item_id} - {name} - {quantity} {unit}" )
            counter += 1
        
        
                    
    if counter == 0:
        print("No matching reagents found.")
    else:        
        print(f"Total matching reagents: {counter}")

# ================ SORT REAGENT NAMES ==============

def sort_reagent_names(inventory):
    names = [item["name"] for item in inventory.values()]
    
    sorted_names = sorted(names)
    return sorted_names

# ================ SORT BY QUANTITIES ==============

def sort_by_quantity(inventory, descending=False):
    """Return inventory records sorted by quantity."""
    result = sorted(
        inventory.items(),
        key=lambda item: item[1]["quantity"],
        reverse=descending
    )
    return result

# ================ SORT BY EXPIRATION ==============

def sort_by_expiration(inventory, descending=False):
    result = sorted(
        inventory.items(),
        key=lambda item:item[1]["expiration"],
        reverse=descending
    )
    return result

def display_sorted_inventory(result):
    for item_id, item in result:
        print(f"{item_id} - {item['name']} - "
              f"{item['quantity']} - {item['expiration']}")