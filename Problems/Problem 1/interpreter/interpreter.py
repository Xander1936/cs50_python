# Get the user input and convert it into variables
x = int(input("Enter Your First number X : "))
y = input("Enter Your Operation Sign : ")
z = int(input("Enter Your Second number Z : "))

# Another solution
# expression = input("Expression: ")
# Convert this into variables
# x, y, z = expression.split(" ")

# Change type of x and z to float
new_x = float(x)
new_z = float(z)
# Calculate the result
if y == "+":
    result = new_x + new_z
if y == "-":
    result = new_x - new_z
if y == "*":
    result = new_x * new_z
if y == "/":
    result = new_x / new_z
# Use round() to format to one decimal place
print(round(result, 1))


