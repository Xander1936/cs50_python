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

# @property is a function that's allow us to decorate another functions.
# @property is a decorator; a function that modify the behaviour of another function.

# Classes comes with some functions inside of them called Methods
# --------------------------------------------------------------
# import sys

# class Student:
    # def __init__(self, name, house):
        # if not name: # or if name == "":
            # sys.exit("Missing name")
            # return None
            # raise ValueError("Missing name")
        # if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            # raise ValueError("Invalid house")
        # self.name = name
        # self.house = house

# def main():
    # student = get_student()
    # print(f"Hello, {student.name} from {student.house}.")

# def get_student():
    # # student = Student() is a new object of the class Student:
    # student = Student()
    # Add a name and a house attributes
    # name and house are instance variables 
    # or attributes of the student() object or instance
    # student.name = input("Name: ")
    # student.house = input("House: ")
    # name = input("Name: ")
    # house = input("House: ")
    # return Student(name, house)
    # like this Student(name, house) the name of the class Student is a function 
    # student = Student(name, house)
    # return student
    # try:
        # return Student(name, house)
    # except ValueError:
        # ...
    
# if __name__ == "__main__":
    # main()
# -----------------------------------------------------
""" class Student:
    def __init__(self, first, middle, last, house):
        if not first:
            raise ValueError("Missing first name")
        if house not in ["Gryffindor","Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid house")
        self.first = first
        self.middle = middle
        self.last = last
        self.house = house
        
def main():
    student = get_student()
    print(f"Hello, {student.first} from {student.house}.")
    
def get_student():
    first = input("First Name: ")
    middle = input("Middle Name: ")
    last = input("Last Name: ")
    house = input("House: ")
    return Student(first, middle, last, house)

if __name__ == "__main__":
    main() """
# -------------------------------------------------

# They are 02 methods in this class __init__() and __str__()
""" class Student:
    def __init__(self, name, house, patronus):
        if not name:
            raise ValueError("Missing name")
        if house not in ["Gryffindor","Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid house")
        self.name = name
        self.house = house
        self.patronus = patronus
        
    def __str__(self):
         return f"{self.name} from {self.house}"

    # Custom method in the class Student
    def charm(self):
        if self.patronus == "Stag":
            return "🐴"
        elif self.patronus == "Otter":
            return "🦦"
        elif self.patronus == "Jack Russel Terrier":
            return "🐶"
        else:
            return "✨"
    
def main():
    student = get_student()
    print("Expecto Patronum!")
    print(student.charm())
    
def get_student():
    name = input("Name: ")
    house = input("House: ")
    patronus = input("Patronus: ")
    return Student(name, house, patronus)

if __name__ == "__main__":
    main() """

# ----------------------------------------------------
""" class Student:
    def __init__(self, name, house):
        # The following Error checking  is moved to the Setter
        if house not in ["Gryffindor","Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid house") 
        self.name = name
        self.house = house
    
    # Convert a student object into a string   
    def __str__(self):
        return f"{self.name} from {self.house}"
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, name):
        if not name:
            raise ValueError("Missing name")
        self._name = name

    # Getter: function for a class that's get some attributes.
    # One argument for the Getter
    @property
    def house(self):
        # Return the value of the house
        return self._house
    
    # Setter: is a function in a class that's set some values.
    # Two argument for the Setter: (self, house)
    @house.setter
    def house(self, house):
        if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin" ]:
            raise ValueError("Invalid house")
        self._house = house
    
def main():
    student = get_student()
    # Remove this line:
    student._house = "Number Four, Privet Drive"
    # to avoid manually values changes and allow only 
    # the setter and the getter instructions: 
    print(student)
    
def get_student():
    name = input("Name: ")
    house = input("House: ")
    return Student(name, house)

if __name__ == "__main__":
    main() """

# -------------------------------------------------------------------------------   
class Student:
    def __init__(self, name, house):
        # The following Error checking  is moved to the Setter
        """ if house not in ["Gryffindor","Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid house") """
        self.name = name
        self.house = house
    
    # Convert a student object into a string   
    def __str__(self):
        return f"{self.name} from {self.house}"
    
    @classmethod
    def get(cls):
        name = input("Name: ")
        house = input("House: ")
        return cls(name, house)

def main():
    student = Student.get()
    print(student)
    
if __name__ == "__main__":
    main()