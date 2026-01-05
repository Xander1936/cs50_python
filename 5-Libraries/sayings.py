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

def main():
    hello("world")
    goodbye("world")
    
def hello(name):
    print(f"Hello, {name}")

def goodbye(name):
    print(f"goodbye, {name}")

#     
if __name__ == "__main__":
    main()
    