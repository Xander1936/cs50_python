# (13:28:47) - (15:57:47) Lecture 9 - Et Cetera 
# docs.python.org/3/howto/
# docs.python.org/3/library/stdtypes.html#set
# type hints
# docs.python.org/3/library/typing.html
# docs.python.org/3/library/functions.html#print
# *args, **kwargs 
# print(*objects, sep=' ', end='\n', file=sys.stdout, flush=false) 
# pip install mypy
# mypy.readthedocs.io
# To Update pip Type: python.exe -m pip install --upgrade pip
# # #
# Map function: map(function, iterable, ...) 
# docs.python.org/3/library/functions.html#map
# 
# filter(function, iterable) 
# docs.python.org/3/library/functions.html#filter

# Dictionary comprehensions
# Enumerate Function: enumerate(iterable, start=0)
# docs.python.org/3/library/functions.html#enumerate
# Generators
# ---------------------------------------------------------------------
# Sorting
""" students = [
    {"name": "Hermione", "house": "Gryffindor"},
    {"name": "Harry", "house": "Gryffindor"},
    {"name": "Ron", "house": "Gryffindor"},
    {"name": "Draco", "house": "Slytherin"},
]

gryffindors = [
    student["name"] for student in students if student["house"] == "Gryffindor"
]

for gryffindor in sorted(gryffindors):
    print(gryffindor) """
    
# ----------------------------------------------------------------
# filter function
""" students = [
    {"name": "Hermione", "house": "Gryffindor"},
    {"name": "Harry", "house": "Gryffindor"},
    {"name": "Ron", "house": "Gryffindor"},
    {"name": "Draco", "house": "Slytherin"},
]

def is_gryffindor(s):
    return s["house"] == "Gryffindor"

gryffindors = filter(is_gryffindor, students)

for gryffindor in gryffindors:
    print(gryffindor["name"]) """
# -------------------------------------------------------------------
# Filter & Sorted Functions togethers 
""" students = [
    {"name": "Hermione", "house": "Gryffindor"},
    {"name": "Harry", "house": "Gryffindor"},
    {"name": "Ron", "house": "Gryffindor"},
    {"name": "Draco", "house": "Slytherin"},
]

def is_gryffindor(s):
    return s["house"] == "Gryffindor"

gryffindors = filter(is_gryffindor, students)

for gryffindor in sorted(gryffindors, key=lambda s: s["name"]):
    print(gryffindor["name"]) """
# --------------------------------------------------------------------------------
# Build dictionaries inside a list
# students = ["Hermione", "Harry", "Ron"]

# Empty List
# gryffindors = []

# For Loop
#for student in students:
    #gryffindors.append({"name": student, "house": "Gryffindor"})

# The same For Loop in one line
# gryffindors = [{"name" : student, "house": "Gryffindor"} for student in students]

# print(gryffindors)
# ---------------------------------------------
""" students = ["Hermione", "Harry", "Ron"]

gryffindors = {student: "Gryffindors" for student in students}

print(gryffindors) """
# ----------------------------------------------------
# Print numerical rank in a list
students = ["Hermione", "Harry", "Ron"]

# for i in range(len(students)):
    # print(i + 1, students[i])

# More easily with the enumerate function
for i, student in enumerate(students):
    print(i + 1, student)