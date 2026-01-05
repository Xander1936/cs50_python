# (13:28:47) - (15:57:47) Lecture 9 - Et Cetera 
# docs.python.org/3/howto/
# docs.python.org/3/library/stdtypes.html#set

students = [
    {"name": "Hermione", "house": "Gryffindor"},
    {"name": "Harry", "house": "Gryffindor"},
    {"name": "Ron", "house": "Gryffindor"},
    {"name": "Draco", "house": "Slytherin"},
    {"name": "Padma", "house": "Ravenclaw"},
]

# Empty List or list() / It's append for a list / houses.append
# houses = []
# It's add for a  Set

houses = set()

for student in students:
    houses.add(student["house"])
    # if student["house"] not in houses:
        # houses.append(student["house"])
        
for house in sorted(houses):
    print(house)