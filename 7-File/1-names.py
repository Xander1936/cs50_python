# (07:00:22) to (08:32:32) Lecture 6 - File "I/O" means "Input And Output" 
# docs.python.org/3/library/functions.html#open
# mkdir create a new folder, rm names.txt removes the file
#docs.python.org/3/library/functions.html#sorted
# Create and write a file

""" names = []

for _ in range(3):
    names.append(input("What's your name? "))

for name in sorted(names):
    print(f"Hello, {name}") """
    
""" name = input("What's your name? ")

file = open("name.txt", "w")
file.write(name)
file.close() """
    
#name = input("What's your name? ")

# "a" here means "append" and "w" means write 
#file = open("names.txt", "a")
# "\n" for a new line 
#file.write(f"{name}\n")
#file.close()

name = input("What's your name? ")

# with helps us to open and close the file:
with open("names.txt", "a") as file:
    file.write(f"{name}\n")