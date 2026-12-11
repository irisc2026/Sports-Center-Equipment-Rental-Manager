import csv


def print_inventory():
    pass
def convert_time():
    pass

def checkout_item():
    max_member_rentals = 1 # Placeholder value

    # Recives inputs from user and standardizes them
    member = input("Please enter the Member's name: ").lower()
    item = input("Please enter the item being rented: ").lower()
    time = convert_time(input("Please enter the current time (HH:MM): "))
    # Rejects invalid times
    if time < 0:
        print("Invalid Time")
        return -1
    quantity = input("Please enter the amount being rented: ")
    if quantity.isdigit():
        quantity = int(quantity)
    else:
        print("Invalid Quantity")
        return -1

    # Finds the item in the inventory and gets the row as a list
    with open("inventory.csv", "r") as inventory:
        reader = csv.reader(inventory)
        for line in reader:
            if line[0] == item:
                item_row = list(line)
        if not item_row:
            print("Item not found in inventory. Items are:")
            print_inventory()
            return -1

    # Makes sure there is enough in the inventory for the rental
    if quantity > item_row["2"]:
        print(f"Not enough {item} in stock")
        return -1

    # Makes sure the member doesn't have too many rentals out already
    with open("rentals.csv", "r") as rentals:
        reader = csv.reader(rentals)
        member_rentals = 0
        for line in reader:
            if line[0] == member and not line[5][1].isdigit():
                member_rentals += 1
    if member_rentals > max_member_rentals:
        print("Please return an item before checking more items out")
        return -1

    # Calculates the due time for the rental and makes sure it falls in the bounds of a 24-hour clock
    due_time = time + convert_time(item_row[3])
    if due_time >= 1440:
        print("Invalid Time")
        return -1
    due_time = f"{due_time // 60}:{due_time % 60}"
    # Adds a new rental to the file
    with open("rentals.csv", "a") as rentals:
        writer = csv.writer(rentals)
        writer.writerow(f"{member},{item},{quantity},{time},{due_time},not returned")

    # Changes the amount available for the item
    with open("inventory.csv", "r") as inventory:
        reader = csv.reader(inventory)
        for row in reader:
            if row[0] == item:
                row[2] -= 1
        item_rows = list(reader)
    with open("inventory.csv", "w") as inventory:
        writer = csv.writer(inventory)
        writer.writerows(item_rows)
    print(f"The rental has been approved and is due at {due_time}")

def is_overdue(member, item, time):
    # Standardizes arguments and rejects invalid time
    member = member.lower()
    item = item.lower()
    time = convert_time(time)
    if time < 0:
        print("Invalid Time")
        return -1
    # Finds the rental and gets the checkout time from the csv
    with open("rentals.csv", "r") as rentals:
        reader = csv.reader(rentals)
        for row in reader:
            if row[0] == member and row[1] == item and not row[5][1].isdigit():
                checkout_time = convert_time(row[3])
    # Checks that a rental was found
    if not checkout_time:
        print("Rental could not be found")
        return -1
    if time > checkout_time:
        return True
    else:
        return False

def return_item():
    # Gets input from user and standardizes them
    member = input("Please enter the Member's Name: ").lower()
    item = input("Please enter the item being returned: ").lower()
    time = convert_time(input("Please enter the current time (HH:MM): "))
    if time < 0:
        print("Invalid Time")
        return -1
    time = f"{time // 60}:{time % 60}"

    # Finds the rental and changes the return time
    with open("rentals.csv", "r") as rentals:
        reader = csv.reader(rentals)
        amount_returned = 0
        for row in reader:
            if row[0] == member and row[1] == item and not row[5][1].isdigit():
                row[5] = time
                amount_returned = row[2]
        # Checks that a rental was found
        if not amount_returned:
            print("Could not find rental")
            return -1
        updated_rentals = list(reader)

    # Rewrites the rentals to update the rental
    with open("rentals.csv", "w") as rentals:
        writer = csv.writer(rentals)
        writer.writerows(updated_rentals)

    # Finds the item in the inventory and updates the amount available
    with open("inventory.csv", "r") as inventory:
        reader = csv.reader(inventory)
        for row in reader:
            if row[0] == item:
                row[2] += amount_returned
        updated_inventory = list(reader)
    with open("inventory.csv", "w") as inventory:
        writer = csv.writer(inventory)
        writer.writerows(updated_inventory)
        
    # Gives confirmation of return and an overdue warning if needed
    if is_overdue(member, item, time):
        print("The rental has been returned past its due time.")
    else:
        print("The rental has been returned.")