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
# docs.python.org/3/library/exceptions.html
# docs.python.org/3/reference/datamodel.html#special-method-names

# @property is a function that's allow us to decorate another functions.
# @property is a decorator; a function that modify the behaviour of another function.

# Classes comes with some functions inside of them called Methods

# inheritance define multiple classes with someone relating each other.

# Here Wizard is a Super Class
# A super Class can accept multiple arguments 
# in this case like name and patronus 
# for example: def __init__(self, name, patronus):

# or the Parent Class of the Student 
# and the Professor's classes

class Vault:
    def __init__(self, galleons=0, sickles=0, knuts=0):
        self.galleons = galleons
        self.sickles = sickles
        self.knuts = knuts
    
    def __str__(self):
        return f"{self.galleons} Galleons, {self.sickles} Sickles, {self.knuts} Knuts."
    
    def __add__(self, other):
        galleons = self.galleons + other.galleons
        sickles = self.sickles + other.sickles
        knuts = self.knuts + other.knuts
        return Vault(galleons, sickles, knuts)
    
potter = Vault(100, 50, 25)
print(potter)

weasley = Vault(25, 50, 100)
print(weasley)

total = potter + weasley
print(total)