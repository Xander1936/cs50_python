# (10:37:35) - (13:28:47) - Object-Oriented Programming 
# get_student() here is a tuple ( similar or like a list 
# means one value returning 02 things inside of it) 

# def main():
    # name = input("Name: ")
    # house = input("House: ")
    # print(f"Hello, {name} from {house}.")
    
# def get_name():
    # return input("Name: ")

# def get_house():
    # return input("House: ")

# if __name__ == "__main__":
    # main()
# -----------------------------------------------
# Returning a tuple
# def main():
    # student = get_student() # or name, house = get_student
    # print(f"Hello, {name} from {house}.")
    # print(f"Hello, {student[0]} from {student[1]}.") 
    
# def get_student():
    # name = input("Name: ")
    # house = input("House: ")
    # [name, house] is a list
    # return [name, house]
    # return [name, house] for a list
    # You can change a list once you create it
    # return (name, house) for a tuple
    # A tuple is not mutable once you create it.

# if __name__ == "__main__":
    # main()
# -----------------------------------------------------------
def main():
    student = get_student()
    if student["name"] == "Padma":
        student["house"] = "Ravenclaw"
    # For the dictionary syntax use the single quotes here
    print(f"Hello {student['name']} from {student['house']}.")

def get_student():
    # A dictionary or dict is a collection of keys and values
    # student = {} is an empty dictionary
    # A dictionary is more mutable 
    # # You can change a dictionary once you create it
    # ----------------------------
    # student = {}
    # student["name"] = input("Name: ")
    # student["house"] = input("House: ")
    # return student
    # ----------------------------
    name = input("Name: ")
    house = input("House: ")
    return {"name": name, "house": house}

if __name__ == "__main__":
    main()