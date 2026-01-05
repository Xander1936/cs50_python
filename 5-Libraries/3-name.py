# (04:51:45) to (06:09:15) 
# Lecture 4 - Libraries
# First import the libraries: 
# random, statistics, sys
# import the packages: 
# modules implemented to the folder 
# and gives accessibility to more functionalities like:
# PyPI website or Python Package Index
# And cowsay allows you to have something on the screen

# sys to import functionalities 
# specific to the system

#sys.argv variable
# argv means argument vector -
# -- is the list of 
# all of the words humans type at the prompt
import sys

# Check for errors
if len(sys.argv) < 2:
    sys.exit("Too few arguments")
# elif len(sys.argv) > 2:
    # sys.exit("Too many arguments")
# else:
    # Print name tags
    # print("Hello, my name is", sys.argv[1])
for arg in sys.argv[1:-1]:
    print("Hello, my name is", arg)

""" try:
    
    print("Hello, my name is", sys.argv[1])
except IndexError:
    print("Too few arguments") """