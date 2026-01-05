# Get user input
answer = input("Input: ")
# Print "Output: " add end="" to print in the same line
print("Output: ", end="")
# Loop through every letter
for letter in answer:
    # Check if it is not vowels whether they are in upper or lower case
    if not letter.lower() in ["a", "e", "i", "o", "u", "y"]:
        # Print the letter
        print(letter, end="")
# Print new line
print()