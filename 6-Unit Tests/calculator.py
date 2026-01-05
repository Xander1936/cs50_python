#(06:09:15) to (07:00:22) Lecture 5 - Unit Tests
# mkdir test creates a new folder named test
# code test/test_hello.py creates a new test file
# code test/__init__.py

# __init__.py named with underscore 
# __init__.py indicates python to treats the test's folder as a package
# Package is a collection of several modules
# In Python, Modules are simply files with the “. py” extension containing Python code 
# that can be imported inside another Python Modules Operations Program. 
# In simple terms, we can consider a module to be the same as a code library 
# or a file that contains a set of functions that you want to include in your application.

def main():
    x = input("What's x? ")
    print("x squared is:", square(x))
    
def square(n):
    return n * n

# Make sure main() will not call itself 
# and will be exported to another file
if __name__ == "__main__":
    main()