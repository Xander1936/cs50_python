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

# docs.python.org/3/howto/
# docs.python.org/3/library/stdtypes.html#set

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
class Wizard:
    def __init__(self, name): 
        if not name:
            raise ValueError("Missing name.")
        self.name = name

class Student(Wizard):
    def __init__(self, name, house):
        super().__init__(name)
        self.house = house
        
    def __str__(self):
        print(f"The Student named {self.name}, belongs to {self.house} House with {professor}.") 
        
    ...

class Professor(Wizard):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject 
        
    ...
    
wizard = Wizard("Albus")
student = Student("Harry", "Gryffindor")
professor = Professor("Severus", "Defense Against the Dark Arts")


