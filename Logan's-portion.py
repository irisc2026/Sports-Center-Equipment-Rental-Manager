def convert_time(time):
    position = time.index(":")
    hours = int(time[:position ])
    minutes = int(time[position + 1:])

    if hours > 23:
        print("Invalid time")
        return -1

    total_minutes = (hours * 60) + minutes
    return total_minutes

def load_data():
    inventory = {}
    from pathlib import Path
    base_dir = Path(__file__).resolve().parent
    file_path = base_dir / "inventory.csv"
    with open(file_path, "r") as file:
        for line in file:
            line = line.strip()
            parts = line.split(",")
            item = parts[0]
            quantity = parts[1]
            inventory[item] = quantity

    return inventory

def save_data(inventory):
    file = open("inventory.csv", "w")

    for item in inventory:
        file.write(item + "," + str(inventory[item]) + "\n")

    file.close()
    print("Data Saved")

def edit_item(inventory):
    item = input("Enter item name: ")
    found = False

    for current_item in inventory:
        if current_item.lower() == item.lower():
            found = True
            quantity = int(input("Enter new quantity: "))
            inventory[current_item] = quantity
            print("Inventory Updated")

    if found == False:
        print("Item Not Found")
        print("Items in Inventory:")

        for current_item in inventory:
            print(current_item)


def main():
    inventory = load_data()
    choice = ""

    while choice != "4":
        print("\nSports Center Equipment Manager")
        print("1. View Inventory")
        print("2. Edit Item")
        print("3. Save Inventory")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            print("\nInventory:")
            for item in inventory:
                print(item + ": " + str(inventory[item]))

        elif choice == "2":
            edit_item(inventory)

        elif choice == "3":
            save_data(inventory)

        elif choice == "4":
            print("Goodbye")

        else:
            print("Invalid Choice")
main()
