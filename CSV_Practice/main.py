"""
Laboratory Inventory Manager - CSV Processing Application

Provides a command-line interface for laboratory inventory
management, CSV data validation, searching, sorting,
and exporting validated datasets.

Author: Marcilia Alves
"""


# IMPORTS

from pathlib import Path
from inventory_functions import (
    load_inventory_json,
    export_inventory_csv,
    import_inventory_csv,
    check_low_stock,
    count_inventory_items,
    search_by_name,
    sort_reagent_names,
    sort_by_quantity,
    sort_by_expiration,
    display_sorted_inventory
)

# FILE PATHS
BASE_DIR = Path(__file__).resolve().parent
JSON_FILE = BASE_DIR.parent / "Laboratory_Inventory" / "inventory.json"
CSV_FILE = BASE_DIR / "inventory_export.csv"
VALIDATED_CSV_FILE = BASE_DIR / "inventory_validated.csv"


# SORTING_MENU
def sorting_menu(inventory):
    """
        Display an interactive menu for sorting laboratory reagents
        by name, quantity, or expiration date.
    
        Args:
            inventory (dict): Validated laboratory inventory.
    
        Returns:
            None
        """
    while True:
        print("\n========== SORTING MENU ==========")
        print("1. Reagent name - Alphabetical")
        print("2. Quantity - Lowest to highest")
        print("3. Quantity - Highest to lowest")
        print("4. Expiration - Earliest to latest")
        print("5. Expiration - Latest to earliest")
        print("6. Return to main menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            result = sort_reagent_names(inventory)

            for name in result:
                print(name)

        elif choice == "2":
            display_sorted_inventory(
                sort_by_quantity(inventory)
            )

        elif choice == "3":
            display_sorted_inventory(
                sort_by_quantity(inventory, True)
            )

        elif choice == "4":
            display_sorted_inventory(
                sort_by_expiration(inventory)
            )

        elif choice == "5":
            display_sorted_inventory(
                sort_by_expiration(inventory, True)
            )

        elif choice == "6":
            print("Returning to main menu...")
            break

        else:
            print("Invalid choice. Please try again.")
            

# MAIN MENU

def main_menu():
    """
    Run the Laboratory Inventory Manager application.

    Load the original and validated inventory data and provide
    options for exporting, validating, displaying, searching,
    counting, and sorting laboratory reagents.

    Returns:
        None
    """
    inventory = load_inventory_json(JSON_FILE)
    
    if inventory is None:
        return

    validated_inventory = import_inventory_csv(
        CSV_FILE, verbose=False
    )

    while True:
        print("\n====== LABORATORY INVENTORY MANAGER ======")
        print("1. Display original inventory")
        print("2. Export original inventory to CSV")
        print("3. Validate CSV data")
        print("4. Export validated inventory")
        print("5. Display validated inventory")
        print("6. Count reagents")
        print("7. Check low stock")
        print("8. Search by reagent name")
        print("9. Sorting menu")
        print("10. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            display_sorted_inventory(inventory.items())

        elif choice == "2":
            if export_inventory_csv(inventory, CSV_FILE):
               validated_inventory = import_inventory_csv(
                CSV_FILE, verbose=False
                )

        elif choice == "3":
            validated_inventory = import_inventory_csv(
                CSV_FILE, verbose=True
            )

        elif choice == "4":
            export_inventory_csv(
                validated_inventory, VALIDATED_CSV_FILE
            )

        elif choice == "5":
            display_sorted_inventory(
                validated_inventory.items()
            )

        elif choice == "6":
            total = count_inventory_items(validated_inventory)
            print(f"Total reagents: {total}")

        elif choice == "7":
            check_low_stock(validated_inventory)

        elif choice == "8":
            search_by_name(validated_inventory)

        elif choice == "9":
            sorting_menu(validated_inventory)

        elif choice == "10":
            print("Closing Laboratory Inventory Manager...")
            break

        else:
            print("Invalid choice. Please try again.")
            
# Start the application
if __name__ == "__main__":
    main_menu()