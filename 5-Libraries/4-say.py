# (04:51:45) to (06:09:15) 
# Lecture 4 - Libraries
# First import the libraries: 
# random, statistics, sys, requests
# import the packages: 
# modules implemented to the folder 
# and gives accessibility to more functionalities like:
#   PyPI website or Python Package Index
# And cowsay allows you to have something on the screen

import cowsay
import sys

if len(sys.argv) == 2:
    #cowsay.cow("Hello, " + sys.argv[1])
    cowsay.trex("Hello, " + sys.argv[1])