Sports Center Equipment Rental Manager - Test Log

Test 1 - View Inventory
Menu Choice: 1
Expected Result: Display all inventory items and quantities.

Actual Result:
Inventory
basketball: 10
volleyball: 8
soccer ball: 8
baseball bat: 6
tennis racket: 6
badminton racket: 8


Status: PASS
Comments: The program should print the inventory after selecting option 1, and it does.


Test 2 - Check Out Equipment
Menu Choice: 2

Input:
Member name: Logan
Item name: Basketball
Quantity: 2
Current time: 7:00

Expected Result: Prompt for member name, item name, quantity, current time, and return time information, then approve rental if valid.

Actual Result:
Rental approved. Due at 08:00

Status: PASS
Comments: The program correctly prompts for all required information when checking out equipment.


Test 3 - View Active Rentals
Menu Choice: 4
Expected Result: Display active rentals including member name, item, quantity, and due time.

Actual Result:
Active Rentals
Logan has 2 basketball due at 08:00

Status: PASS
Comments: The program correctly shows who has equipment checked out, the quantity, and the due time.


Test 4 - Overdue Summary
Menu Choice: 5
Input:
Current time: 10:00

Expected Result: Display all overdue rentals and daily summary statistics.

Actual Result: 
Overdue Rentals
Logan - basketball

Daily Summary
Total rentals: 3
Still out: 1
Overdue: 1


Status: PASS
Comments: The program asks for the current time, identifies overdue rentals, and displays rental statistics.


Test 5 - Return Equipment Late
Menu Choice: 3
Input:
Member name: Logan
Item: Basketball
Return time: 9:00

Expected Result: Indicate that equipment was returned late.

Actual Result:
Returned late

Status: PASS
Comments: The program correctly detects and reports a late return.


Test 6 - Return Equipment On Time
Menu Choice: 2 then 3
Check-Out Input:
Member name: Fred
Item name: Volleyball
Quantity: 4
Current time: 7:00

Return Input:
Member name: Fred
Item: Volleyball
Return time: 8:00

Actual Result:
Returned on time

Status: PASS
Comments: The program correctly identifies an on-time return.


Test 7 - Edit Inventory (Item Not Found)
Menu Choice: 6
Input:
Item name: Tennis ball

Expected Result: Display an error message when the item does not exist.

Actual Result:
Item Not Found

Status: PASS
Comments: The program correctly reports when an inventory item cannot be found.


Test 8 - Edit Inventory (Update Quantity)
Menu Choice: 6
Input:
Item name: baseball bat
New quantity: 3

Expected Result: Update inventory quantity.

Actual Result:
Inventory Updated

Status: PASS
Comments: The program successfully updates the inventory quantity.


Test 9 - Verify Updated Inventory
Menu Choice: 1
Expected Result: Show updated inventory values.

Actual Result:
Inventory
basketball: 10
volleyball: 8
soccer ball: 8
baseball bat: 3
tennis racket: 6
badminton racket: 8


Status: PASS
Comments: Inventory reflects the updated quantity for baseball bats.


Test 10 - Save and Exit
Menu Choice: 7
Expected Result: Save data and exit the program.

Actual Result:
Data Saved
Goodbye

Status: PASS
Comments: The program saves inventory data and exits normally.


Test 11 - Invalid Menu Choice
Menu Choice: 8
Expected Result: Reject invalid menu selections.

Actual Result:
Invalid choice

Status: PASS 
Comments: The program only accepts menu choices from 1 through 7.


Test 12 - Check Out Nonexistent Item
Menu Choice: 2
Input:
Member name: Egg
Item name: Egg

Expected Result: Display item not found message.

Actual Result:
Item not found

Status: PASS
Comments: The program correctly prevents checkout of items that do not exist.


Test 13 - Non-Numeric Quantity Input
Menu Choice: 2

Input:
Member name: bob
Item name: basketball
Quantity: e

Expected Result:
Handle invalid input safely and display an error message without crashing.

Actual Result:
Quantity: e
Invalid Quantity

Status: PASS
Comments: The program correctly detects that the quantity entered is not a valid integer and displays an error message instead of crashing. This confirms that input validation for the quantity field is working as expected.


Test 14 - Invalid Time During Checkout
Menu Choice: 2
Input:
Member name: Egg
Item name: basketball
Quantity: 3
Current time: 930

Expected Result: Reject improperly formatted time.

Actual Result:
Invalid time

Status: PASS
Comments: The program correctly detects and rejects invalid time formats.


Test 15 - No Active Rentals
Menu Choice: 4
Expected Result: Inform the user that there are no rentals currently checked out.

Actual Result:
Active Rentals
No active rentals

Status: PASS
Comments: The program correctly displays a message when no rentals are active.


Test 16 - Invalid Time During Overdue Check
Menu Choice: 5
Input:
Current time: 22

Expected Result: Reject improperly formatted time.

Actual Result:
Invalid time

Status: PASS
Comments: The program correctly validates time input before processing overdue rentals.


Test 17 - Edit Inventory With Invalid Item
Menu Choice: 6
Input:
Item name: tennisball

Expected Result: Display item not found message.

Actual Result:
Item Not Found

Status: PASS
Comments: The program correctly handles attempts to edit nonexistent inventory items.


Test 18 - Save and Exit (Final Verification)
Menu Choice: 7
Expected Result: Save all data and close the application.

Actual Result:
Data Saved
Goodbye

Status: PASS
Comments: The program successfully saves data and exits the main loop.


Test Summary
Result	    Count
PASS	        18
FAIL	         0
Total Tests 	18

Known Issue: The program crashes when a non-integer value is entered for the quantity field during checkout. Input validation should be added before converting the quantity to an integer.
