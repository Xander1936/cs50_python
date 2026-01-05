# Variable to keep track
amount_due = 50

# Loop until amount_due is greater than 0
while amount_due > 0:
    # Print the amount due
    print("Amount Due: ", amount_due)
    # Ask the user to insert coin
    coin = int(input("Insert coin: "))
    # Check if coin is 25, 10 or 5 cents
    if coin in [25, 10, 5]:
        # Subtract value from amount_due
        amount_due -= coin
        # print("Amount Due: ", amount_due)
# Calculate change_owed with the absolute value abs(cls)
change_owed = abs(amount_due)
# Print the result
print("Change Owed: ", change_owed)