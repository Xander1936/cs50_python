# (10:37:35) - (13:28:47) - Object-Oriented Programming 
# get_student() here is a tuple ( similar or like a list 
# means one value returning 02 things inside of it) 
# CLASSES
# docs.python.org/3/tutorial/classes.html

# docs.python.org/3/library/functions//html#int
# class int(x, base=10)

# docs.python.org/3/library/stdtypes.html#str
# class str(object='')
# str.lower()
# str.strip([chars])
# list
# docs.python.org/3/library/stdtypes.html#list
# docs.python.org/3/tutorial/datastructures.html
# class list([iterable])
# list.append(x)
# dict: docs.python.org/3/library/stdtypes.html#dict

# Class methods
# @classmethod

# -------------------------------------------------------
""" import random

houses = ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]

def sort(name):
    print(name, "is in", random.choice(houses))

sort("Harry") """
    
# -------------------------------------------------------
""" import random

class Hat:
    def __init__(self):
        self.houses = ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]
    
    def sort(self, name):
        print(name, "is in", random.choice(self.houses))
    
# Hat() object
hat = Hat()
hat.sort("Harry") """ 
# ------------------------------------------------------
""" import random

class Hat:
    houses = ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]
    
    @classmethod
    def sort(cls, name):
        print(name, "is in", random.choice(cls.houses))

Hat.sort("Harry")  """
# ------------------------------------------------------
