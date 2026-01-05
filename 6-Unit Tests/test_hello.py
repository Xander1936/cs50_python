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


from hello import hello

def test_default():
    assert hello() == "Hello, world"

def test_argument():
    assert hello("David") == "Hello, David"
    for name in ["Hermione", "Harry", "Ron"]:
        assert hello(name) == f"Hello, {name}"
    