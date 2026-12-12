# Sports Center Equipment Rental Manager

## Purpose
A terminal program for front-desk staff at a sports center to keep track of equipment. Staff can see how many items are left, check items out to members, record returns, and see who has what and what is overdue. Data is saved to CSV files, so it is still there the next time the program runs.

## Team Members
- Iris Chambers (GitHub: irisc2026)
- Logan Means (GitHub: LoganMeans75)
- Dante Flores (GitHub: Etnad-Serolf)

## Approved Features
1. **Inventory management:** view stock and update item totals.
2. **Equipment checkout:** checks stock, limits each member to 3 items, and sets a due time based on the item's max rental hours.
3. **Equipment return:** updates stock and flags late returns.
4. **Rental tracking and reports:** shows active rentals, an overdue list, and a daily summary.

## Python Version
Python 3.14.2

## How to Run
Open a terminal in the project folder, then run:

```
python Sports-Center-Equipment-Rental-Manager.py
```

## Files
| File | Description |
|---|---|
| `Sports-Center-Equipment-Rental-Manager.py` | The program |
| `inventory.csv` | One row per item: name, total, available, max_hours |
| `rentals.csv` | One row per rental: member, item, quantity, checkout_time, due_time, return_time. Times are saved as minutes since midnight, and return_time is blank while the item is still out |
| `Testlog.md` | Record of our tests and results |
| `README.md` | This file |

## How to Use
The program shows a menu. Type a number and press Enter:

1. View inventory
2. Check out equipment
3. Return equipment
4. View active rentals
5. Overdue and summary report
6. Update inventory item
7. Save and exit

Tips:
- Enter times in 24-hour format, like `14:30`.
- Member and item names are not case sensitive.
- Choose 7 to exit. Data is also saved after each change.

## Known Limitations
- Rentals must be returned the same day.
- Each member can have at most 3 items out at a time.
- Items can be updated but not added or removed.
- Court rentals are not included.
- The program must be run from the project folder so it can find the CSV files.
- If `rentals.csv` has bad data, the program starts with no rentals.