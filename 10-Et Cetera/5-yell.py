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
# ------------------------------------------------------------
# def main():
#     yell("This is CS50")
    
# def yell(phrase):
#     print(phrase.upper())

# if __name__ == "__main__":
#     main()
# -------------------------------------------------------
# Another unpacking technic with the lists
""" def main():
    yell(["This", "is", "CS50"])
    
def yell(words):
    uppercased = []
    for word in words:
        uppercased.append(word.upper())
    # *uppercased unpacked the uppercased's list
    print(*uppercased)
    
if __name__ == "__main__":
    main() """
# --------------------------------------------------------
""" def main():
    yell("This", "is", "CS50")
    
def yell(*words):
    uppercased = []
    for word in words:
        uppercased.append(word.upper())
    # *uppercased unpacked the uppercased's list
    print(*uppercased)
    
if __name__ == "__main__":
    main()     """
# -----------------------------------------------------------
""" # Here the map() function
def main():
    yell("This", "is", "CS50")
# *words = args
def yell(*words):
    uppercased = map(str.upper, words)
    print(*uppercased)

if __name__ == "__main__":
    main() """
# ---------------------------------------------------------
def main():
    yell("This", "is", "CS50")

def yell(*words):
    uppercased = [word.upper() for word in words]
    print(*uppercased)
    
if __name__ == "__main__":
    main()