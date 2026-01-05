# (04:51:45) to (06:09:15) 
# Lecture 4 - Libraries
# First import the libraries: 
# random, statistics, sys, requests
# import the packages: 
# modules implemented to the folder 
# and gives accessibility to more functionalities like:
#   PyPI website or Python Package Index
# And cowsay allows you to have something on the screen

import sys

from sayings import hello
# You can also import the goodbye's module 
# from sayings.py 

if len(sys.argv) == 2:
    hello(sys.argv[1]) # goodbye(sys.argv[1])