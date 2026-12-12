def print_inventory(inventory):
    print("\nInventory:")
    if len(inventory) == 0:
        print("No items in inventory.")
    else:
        for item in inventory:
            info = inventory[item]
            print(f"{item} : {info['available']} available of {info['total']}")

def load_rentals():
    rentals = []
    try:
        file = open("rentals.csv", "r")
    except FileNotFoundError:
        print("No rentals file found. Starting with no rentals.")
        return rentals

    try:
        for line in file:
            line = line.strip()
            parts = line.split(",")
            if line != "" and parts[0] != "member":
                if parts[5] == "":
                    return_time = None
                else:
                    return_time = int(parts[5])
                rental = {
                    "member": parts[0],
                    "item": parts[1],
                    "quantity": int(parts[2]),
                    "checkout_time": int(parts[3]),
                    "due_time": int(parts[4]),
                    "return_time": return_time
                }
                rentals.append(rental)
    except ValueError:
        print("The rentals file has bad data. Starting with no rentals.")
        rentals = []
    except IndexError:
        print("The rentals file has bad data. Starting with no rentals.")
        rentals = []

    file.close()
    return rentals

def format_time(minutes):
    hours = minutes // 60
    mins = minutes % 60
    return f"{hours:02d}:{mins:02d}"

def print_rentals_out(rentals):
    print("\nActive rentals:")
    found = False
    for rental in rentals:
        if rental["return_time"] is None:
            found = True
            print(f"{rental['member']} has {rental['quantity']} {rental['item']}, due at {format_time(rental['due_time'])}")
    if found == False:
        print("No active rentals.")

def save_rentals(rentals):
    file = open("rentals.csv", "w")
    file.write("member,item,quantity,checkout_time,due_time,return_time\n")
    for rental in rentals:
        if rental["return_time"] is None:
            returned = ""
        else:
            returned = str(rental["return_time"])
        file.write(f"{rental['member']},{rental['item']},{rental['quantity']}, {rental['checkout_time']},{rental['due_time']},{returned}\n")
    file.close()

def print_summary():
    time_text = input("Enter the current time (HH:MM): ")
    try:
        now = convert_time(time_text)
    except ValueError:
        now = None
    if now is None or now < 0:
        print("Please enter the time like 14:30.")
        return

    print("\nOverdue rentals:")
    overdue_count = 0
    out_count = 0
    for rental in rentals:
        if rental["return_time"] is None:
            out_count += 1
            if now > rental["due_time"]:
                overdue_count += 1
                print(f"{rental['member']} has {rental['quantity']} {rental['item']} (was due at {format_time(rental['due_time'])})")
    if overdue_count == 0:
        print("No overdue rentals.")

    print("\nDaily summary:")
    print(f"Total checkouts: {len(rentals)}")
    print(f"Rentals still out: {out_count}")
    print(f"Overdue: {overdue_count}")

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
        print("5. Overdue and summary report")
        print("6. Add or update inventory item")
        print("7. Save and exit")

        choice = input("Select an option from 1-7: ")

        if choice == "1":
            print_inventory(inventory)
        elif choice == "2":
            checkout_item(inventory, rentals)
            save_data(inventory)
            save_rentals(rentals)        
        elif choice == "3":
            return_item(inventory, rentals)
            save_data(inventory)
            save_rentals(rentals)
        elif choice == "4":
            print_rentals_out(rentals)
        elif choice == "5":
            print_summary(rentals)
        elif choice == "6":
            edit_item(inventory)
            save_data(inventory)
            save_rentals(rentals)
        elif choice == "7":
            save_data(inventory)
            save_rentals(rentals)
            print("Goodbye")
        else:
            print("Please pick a choice from 1-7.")

main()