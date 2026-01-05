# (07:00:22) to (08:32:32) Lecture 6 - File I/O 
# docs.python.org/3/library/functions.html#open
# mkdir create a new folder, rm names.txt removes the file
# Read a file
#docs.python.org/3/library/functions.html#sorted

# "r" is for read (the file)
""" with open("names.txt", "r") as file:
    lines = file.readlines()
    
for line in lines:
    print("Hello,", line.rstrip())
 """

""" with open("names.txt", "r") as file:
    for line in file:
        print("Hello,", line.rstrip()) """

# More interesting with sorting list        
""" names = []

with open("names.txt") as file:
    for line in file:
        names.append(line.rstrip())

for name in sorted(names):
    print(f"Hello, {name}") """

""" with open("names.txt") as file:
    # sorted in ascending order (#descending)
    for line in sorted(file):
        print("Hello,", line.rstrip()) """
        
names = []

with open("names.txt") as file:
    for line in file:
        names.append(line.rstrip())
# sorted in descending order
for name in sorted(names, reverse=True):
    print(f"Hello, {name}")
