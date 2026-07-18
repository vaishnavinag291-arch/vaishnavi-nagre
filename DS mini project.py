import os

LOST_FILE = "lost_items.txt"
FOUND_FILE = "found_items.txt"

# Create files if they don't exist
for file in [LOST_FILE, FOUND_FILE]:
    if not os.path.exists(file):
        open(file, "w").close()

def add_item(file_name, item_type):
    print(f"\n--- Add {item_type} Item ---")
    name = input("Item Name: ")
    description = input("Description: ")
    location = input("Location: ")
    contact = input("Contact Number: ")

    with open(file_name, "a") as file:
        file.write(f"{name}|{description}|{location}|{contact}\n")

    print(f"{item_type} item added successfully!\n")

def view_items(file_name, title):
    print(f"\n--- {title} ---")

    with open(file_name, "r") as file:
        items = file.readlines()

    if not items:
        print("No records found.\n")
        return

    for i, item in enumerate(items, start=1):
        name, desc, loc, contact = item.strip().split("|")
        print(f"\nRecord {i}")
        print(f"Item Name   : {name}")
        print(f"Description : {desc}")
        print(f"Location    : {loc}")
        print(f"Contact     : {contact}")
    print()

def search_item():
    keyword = input("\nEnter item name to search: ").lower()
    found = False

    print("\nSearching Lost Items...")
    with open(LOST_FILE, "r") as file:
        for line in file:
            if keyword in line.lower():
                print("Lost:", line.strip().replace("|", " | "))
                found = True

    print("\nSearching Found Items...")
    with open(FOUND_FILE, "r") as file:
        for line in file:
            if keyword in line.lower():
                print("Found:", line.strip().replace("|", " | "))
                found = True

    if not found:
        print("No matching item found.")
    print()

def menu():
    while True:
        print("========== LOST & FOUND PORTAL ==========")
        print("1. Report Lost Item")
        print("2. Report Found Item")
        print("3. View Lost Items")
        print("4. View Found Items")
        print("5. Search Item")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_item(LOST_FILE, "Lost")
        elif choice == "2":
            add_item(FOUND_FILE, "Found")
        elif choice == "3":
            view_items(LOST_FILE, "Lost Items")
        elif choice == "4":
            view_items(FOUND_FILE, "Found Items")
        elif choice == "5":
            search_item()
        elif choice == "6":
            print("Thank you for using Lost & Found Portal!")
            break
        else:
            print("Invalid choice! Try again.\n")

menu()