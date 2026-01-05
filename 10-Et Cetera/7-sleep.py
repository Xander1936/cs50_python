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
# docs.python.org/3/howto/functional.html#generators
# Yield (instead of return) tells python to return one value at the time.
# Iterators
# -------------------------------------------------------------
# Generators : Count sheep
# n = int(input("What's n? "))

# for i in range(n):
    # print("🐑" * i)
# -------------------------------------------------------------
""" def main():
    n = int(input("What's n? "))
    for i in range(n):
        print(sheep(i + 1))
        
def sheep(n):
    return "🐑" * n

if __name__ == "__main__":
    main() """
# --------------------------------------------------------
""" def main():
    n = int(input("What's n? "))
    for s in sheep(n):
        print(s)

def sheep(n):
    flock = []
    for i in range(n):
        flock.append("🐑" * (i + 1))
    return flock

if __name__ == "__main__":
    main() """
# ---------------------------------------------------------
# Yield (instead of return) tells python to return one value at the time. 
def main():
    n = int(input("What's n? "))
    for s in sheep(n):
        print(s)
        
def sheep(n):
    for i in range(n):
        yield "🐑" * (i + 1)

if __name__ == "__main__":
    main()