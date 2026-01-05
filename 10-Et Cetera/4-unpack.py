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

# ---------------------------------------------------
""" first, _ = input("What's your name? ").split(" ")
print(f"Hello, {first}.") """
# ---------------------------------------------------
#def total(galleons, sickles, knuts):
    #return (galleons * 17 + sickles) * 29 + knuts

# List elements order: coins[0], coins[1], coins[2]
#coins = [100, 50, 25]

# You can replace coins[0], coins[1], coins[2] with *coins
#print(total(*coins), "Knuts.")
# --------------------------------------------------------
# def total(galleons, sickles, knuts):
    # return (galleons * 17 + sickles) * 29 + knuts

# Dictionary
# coins = {"galleons": 100, "sickles": 50, "knuts": 25}

# print(total(galleons=100, sickles=50, knuts=25), "Knuts.")

# Use the Dictionary elements and passing them in a list
# print(total(coins["galleons"], coins["sickles"], coins["knuts"]), "Knuts.")

# Unpacking
# Here you can replace the dict args with **coins
# Python will access to them in the order for us automatically
# The unpacking will not work if the number of 
# the args is not equal as expected
# print(total(**coins), "Knuts.")
# -------------------------------------------------------------
# *args, **kwargs
# def f(*args, **kwargs):
#     print("Named:", args)

# f(100, 50, 25)
# -------------------------------------------------------------
# Automatically create a dictionary with args 
# (however the number of the args we want or we needed)
# def f(*args, **kwargs):
#     print("Named:", kwargs)
    
# f(galleons=100, sickles=50, knuts=25)
# -------------------------------------------------------------
# You can pass a various number of args inside the print function
""" def print(*objects, sep=" ", end="\n", ...):
    for object in objects:
        ... """