# (07:00:22) to (08:32:32) Lecture 6 - File I/O 
# docs.python.org/3/library/functions.html#open
# mkdir create a new folder, rm names.txt removes the file
# Read a file


#docs.python.org/3/library/functions.html#sorted
# docs.python.org/3/library/csv.html

""" with open("students.csv") as file:
    for line in file:
        # "rstrip()" means read and go to a new line
        # "split(",")" means separates the 2 columns
        row = line.rstrip().split(",")
        print(f"{row[0]} is in {row[1]}") """
        
""" with open("students.csv") as file:
    for line in file:
        # "rstrip()" means read and go to a new line
        # "split(",")" means separates the 2 columns
        name, house = line.rstrip().split(",")
        print(f"{name} is in {house}") """
        
"""students = []

with open("students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        students.append(f"{name} is in {house}")
        
for student in sorted(students):
    print(student) """

""" import csv
   
students = [] """

#with open("students.csv") as file:
    #for line in file:
        # Paired key("name") and value("house") 
        # in an empty dictionary called student
        #student = {}
        #student["name"] = name
        #student["house"] = house
        # name, house = line.rstrip().split(",")
        # Paired key/value in one line 
        # in the dictionary called student
        # student = {"name": name, "house": house}
        # students.append(student)

""" def get_name(student):
    return student["name"]

def get_house(student):
    return student["house"] """

# import csv

# students = []
   
# with open("students.csv") as file:
    # reader(file) solves the problem of syntax (comas, quotes) in the csv file
    # reader = csv.reader(file)
    # for name, home in reader: # for row in reader ... "name": row[0], "home":[1]
        # students.append({"name": name, "home": home})

# The function get_name here becomes 
# a key parameter of the function 
# sorted() the key can be key=get_house 
# or key=get_name with the get_name(student) 
# and get_house(student) functions 
# instead you can replace it directly with
# a lambda function (it's anonymous functions)
# Lambda function can take multiple parameters 
# like key=lambda student, x, y: student["name"] 
# or key=lambda student, x, y: student["house"]
#for student in sorted(students, key=lambda student: student["name"], reverse=True):
    # Change is in to is from 
    # and in the csv file use the double quotes 
    # to add more options separate with the coma between
    #print(f"{student['name']} is from {student['home']}")

import csv

students = []

with open("students.csv") as file:
    # Take the first row of the csv file, 
    # and name title's the columns
    reader = csv.DictReader(file)
    for row in reader:
        students.append({"name": row["name"], "home": row["home"]})

for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is from {student['home']}")