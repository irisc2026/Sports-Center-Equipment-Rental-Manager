import csv


def print_inventory():
    pass
def convert_time():
    pass

def checkout_item(member, item, quantity, time):
    max_member_rentals = 1 # Placeholder value

    # Converts arguments into standard form and rejects data that is given in the wrong format
    member = member.lower()
    item = item.lower()
    time = convert_time(time)
    if not time:
        print("Invalid Time")
        return
    if quantity.isdigit():
        quantity = int(quantity)
    else:
        print("Invalid Quantity")
        return

    # Finds the item in the inventory and gets the row as a list
    with open("inventory.csv", "r") as inventory:
        reader = csv.reader(inventory)
        for line in reader:
            if line[0] == item:
                item_row = list(line)
        if not item_row:
            print("Item not found in inventory. Items are:")
            print_inventory()
            return

    # Makes sure there is enough in the inventory for the rental
    if quantity > item_row["2"]:
        print(f"Not enough {item} in stock")
        return

    # Makes sure the member doesn't have too many rentals out already
    with open("rentals.csv", "r") as rentals:
        reader = csv.reader(rentals)
        member_rentals = 0
        for line in reader:
            if line[0] == member:
                member_rentals += 1
    if member_rentals > max_member_rentals:
        print("Please return an item before checking more items out")
        return

    # Calculates the due time for the rental and makes sure it falls in the bounds of a 24-hour clock
    due_time = str(time + item_row[3])
    if due_time >= 2400:
        due_time -= 2400
    due_time = due_time[0:1] + ":" + due_time[2:3]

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

def is_overdue(member, item, time):
    member = member.lower()
    item = item.lower()
    time = convert_time(time)
    if not time:
        print("Invalid Time")
        return
    with open("rentals.csv", "r") as rentals:
        reader = csv.reader(rentals)
        for row in reader:
            if row[0] == member and row[1] == item:
                checkout_time = convert_time(row[3])
    if time > checkout_time:
        return True
    else:
        return False
                