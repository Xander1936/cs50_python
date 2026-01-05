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
# pyttsx3 is the python library
# in the cmd line: python -m pip install pyttsx3
# ----------------------------------------------------------------------------
import cowsay
# pyttsx3 is the python library
import pyttsx3

# initialize the pyttsx3's library
engine = pyttsx3.init()
this = input("What's this? ")
cowsay.cow(this)
engine.say(this)
engine.runAndWait()


