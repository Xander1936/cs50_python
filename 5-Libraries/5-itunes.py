# (04:51:45) to (06:09:15) 
# Lecture 4 - Libraries
# First import the libraries: 
# random, statistics, sys, requests
# import the packages: 
# modules implemented to the folder 
# and gives accessibility to more functionalities like:
#   PyPI website or Python Package Index
# And cowsay allows you to have something on the screen

# API requests
# API: Application Programming Interface
# JSON: JavaScript Object Notation

# docs.python.org/3/library/json.html

# Une API (application programming interface ou « interface de programmation d'application ») 
# est une interface logicielle qui permet de « connecter » un logiciel ou un service à un autre logiciel 
# ou service afin d'échanger des données et des fonctionnalités.

import json
import requests
import sys

if len(sys.argv) != 2:
    sys.exit()
    
response  = requests.get("https://itunes.apple.com/search?entity=song&limit=50&term=" + sys.argv[1])
print(json.dumps(response.json(), indent=2))

o = response.json()
for result in o["results"]:
    print(result["trackName"])