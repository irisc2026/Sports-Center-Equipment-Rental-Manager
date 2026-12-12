def convert_time(time):
    try:
        position = time.index(":")
        hours = int(time[:position])
        minutes = int(time[position + 1:])

        if hours > 23 or minutes > 59:
            return -1

        total_minutes = (hours * 60) + minutes
        return total_minutes

    except ValueError:
        return -1

def format_time(minutes):
    hours = minutes // 60
    mins = minutes % 60
    return f"{hours:02d}:{mins:02d}"

from pathlib import Path

def load_data():
    inventory = {}

    base_dir = Path(__file__).resolve().parent
    file_path = base_dir / "inventory.csv"

    try:
        with open(file_path, "r") as file:
            for line in file:
                line = line.strip()

                if line == "":
                    continue

                parts = line.split(",")

                if len(parts) >= 2:
                    try:
                        inventory[parts[0]] = int(parts[1])
                    except ValueError:
                        continue

    except FileNotFoundError:
        print("Inventory file not found.")

    return inventory

def save_data(inventory):
    with open("inventory.csv", "w") as file:
        for item in inventory:
            file.write(f"{item},{inventory[item]}\n")

    print("Data Saved")

def edit_item(inventory):
    item = input("Enter item name: ")

    if item in inventory:
        quantity = int(input("Enter new quantity: "))
        inventory[item] = quantity
        print("Inventory Updated")
    else:
        print("Item Not Found")

def print_inventory(inventory):

    print("\nInventory")

    if len(inventory) == 0:
        print("No items available")
        return

    for item in inventory:
        print(f"{item}: {inventory[item]}")

def load_rentals():
    rentals = []

    try:
        file = open("rentals.csv", "r")

        for line in file:
            line = line.strip()

            if line == "":
                continue

            parts = line.split(",")

            if parts[0] == "member":
                continue

            rental = {
                "member": parts[0],
                "item": parts[1],
                "quantity": int(parts[2]),
                "checkout_time": int(parts[3]),
                "due_time": int(parts[4]),
                "return_time": None if parts[5] == "" else int(parts[5])
            }

            rentals.append(rental)

        file.close()

    except FileNotFoundError:
        print("No rentals file found.")

    return rentals

def save_rentals(rentals):

    with open("rentals.csv", "w") as file:

        file.write(
            "member,item,quantity,checkout_time,due_time,return_time\n"
        )

        for rental in rentals:

            returned = ""

            if rental["return_time"] is not None:
                returned = str(rental["return_time"])

            file.write(
                f"{rental['member']},"
                f"{rental['item']},"
                f"{rental['quantity']},"
                f"{rental['checkout_time']},"
                f"{rental['due_time']},"
                f"{returned}\n"
            )

def checkout_item(inventory, rentals):

    member = input("Member name: ")
    item = input("Item name: ").strip().lower()

    if item not in inventory:
        print("Item not found")
        return

    quantity = input("Quantity: ")

    if quantity.isdigit():
        quantity = int(quantity)
    else:
        print("Invalid Quantity")
        return -1

    if quantity > inventory[item]:
        print("Not enough inventory")
        return

    current_time = convert_time(
        input("Current time (HH:MM): ")
    )

    if current_time < 0:
        print("Invalid time")
        return

    due_time = current_time + 60

    rentals.append({
        "member": member,
        "item": item,
        "quantity": quantity,
        "checkout_time": current_time,
        "due_time": due_time,
        "return_time": None
    })

    inventory[item] -= quantity

    print(
        f"Rental approved. Due at {format_time(due_time)}"
    )

def return_item(inventory, rentals):

    member = input("Member name: ")
    item = input("Item: ").strip().lower()

    for rental in rentals:

        if (
            rental["member"] == member and
            rental["item"] == item and
            rental["return_time"] is None
        ):

            current_time = convert_time(
                input("Return time (HH:MM): ")
            )

            rental["return_time"] = current_time

            inventory[item] += rental["quantity"]

            if current_time > rental["due_time"]:
                print("Returned late")
            else:
                print("Returned on time")

            return

    print("Rental not found")

def print_rentals_out(rentals):

    print("\nActive Rentals")

    found = False

    for rental in rentals:

        if rental["return_time"] is None:

            found = True

            print(
                f"{rental['member']} has "
                f"{rental['quantity']} "
                f"{rental['item']} "
                f"due at "
                f"{format_time(rental['due_time'])}"
            )

    if not found:
        print("No active rentals")

def print_summary(rentals):

    time_text = input("Enter current time (HH:MM): ")

    now = convert_time(time_text)

    if now < 0:
        print("Invalid time")
        return

    overdue = 0
    out_count = 0

    print("\nOverdue Rentals")

    for rental in rentals:

        if rental["return_time"] is None:

            out_count += 1

            if now > rental["due_time"]:

                overdue += 1

                print(
                    f"{rental['member']} - "
                    f"{rental['item']}"
                )

    print("\nDaily Summary")

    print(f"Total rentals: {len(rentals)}")
    print(f"Still out: {out_count}")
    print(f"Overdue: {overdue}")

def main():

    inventory = load_data()
    rentals = load_rentals()

    choice = ""

    while choice != "7":

        print("\n=== Sports Center Equipment Rental ===")
        print("1. View inventory")
        print("2. Check out equipment")
        print("3. Return equipment")
        print("4. View active rentals")
        print("5. Overdue summary")
        print("6. Edit inventory")
        print("7. Save and exit")

        choice = input("Choice: ")

        if choice == "1":
            print_inventory(inventory)

        elif choice == "2":
            checkout_item(inventory, rentals)

        elif choice == "3":
            return_item(inventory, rentals)

        elif choice == "4":
            print_rentals_out(rentals)

        elif choice == "5":
            print_summary(rentals)

        elif choice == "6":
            edit_item(inventory)

        elif choice == "7":
            save_data(inventory)
            save_rentals(rentals)
            print("Goodbye")

        else:
            print("Invalid choice")


main()
