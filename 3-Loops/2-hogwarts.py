# (02:46:23) to (04:07:10) Lecture 2 - Loops
# Terminal: cd ..
# Terminal: cd "3-Loops"
# Terminal: code 2-hogwarts.py

# First make a List calls students
#students = ["Hermione", "Harry", "Ron"]

#print(students[0])
#print(students[1])
#print(students[2])

# Loop in a list
#for student in students:
    #print(student)

# i + 1 pour créer les éléments de la liste qui
# commencent avec la numérotation 1-, 2-, 3- etc ...  
# Loop in a list with numerotation;
# "len" ou "length" transforms the list 
# ,count and returns the number of elements in the list
#for i in range(len(students)):
    #print(i + 1, students[i])
    
#for i in range(6):
    #print("meow")
    
# "Dict" or Dictionary is a Data Structure 
# that allows you to associates 
# one value with another

""" students = {
    "Hermione": "Gryffindor",
    "Harry": "Gryffindor",
    "Ron": "Gryffindor",
    "Draco": "Slytherin",
}

for student in students:
    print(student, students[student], sep=", ") """
    
students = [
    # First dictionary
    {"Name": "Hermione", "House": "Gryffindor", "Patronus": "Otter"},
    # Second dictionary
    {"Name": "Harry", "House": "Gryffindor", "Patronus": "Stag"},
    # Third dictionary
    {"Name": "Ron", "House": "Gryffindor", "Patronus": "Jack Russel Terrier"},
    # Fourth dictionary
    {"Name": "Draco", "House": "Slytherin", "Patronus": None}    
]

for student in students:
    print(student["Name"], student["House"], student["Patronus"], sep=", ")    