# Conditionals: 01:50:24 to 02:46:23
#Terminal: cd "2-Conditionals"
# Terminal: Code house.py
# != means not equal to

# The function match with the cases
# like in JavaScript can replace the if/elif/else conditions in Python 

# First set the variable "name"
name = input("What's your name? ")

#if name == "Harry" or name == "Hermione" or name == "Ron":
    #print("Gryffindor")
#elif name == "Draco":
    #print("Slytherin")
#else:
    #print("Who?")

# "&&" means "and" in JavaScript
# "|" means "or" like "||" means "or" in JavaScript
match name:
    case "Harry" | "Hermione" | "Ron":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print("Who?")