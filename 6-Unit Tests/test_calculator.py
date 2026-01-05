#(06:09:15) to (07:00:22) Lecture 5 - Unit Tests
# pytest is a tool (you can download) to 
# automate unit tests in python
# pip install pytest
# pip install -U pytest
# pip install --upgrade --user pip
# docs.pytest.org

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


import pytest

from calculator import square

def main():
    test_square()
# First part
# Always make sure to test severals
def test_square():
    # Eg of manual tests
    """ if square(2) != 4:
        print("2 squared was not 4")
    if square(3) != 9:
        print("3 squared was not 9")
    """
""" try:
    assert square(2) == 4
except AssertionError:
    print("2 squared was not 4")
try:
    assert square(3) == 9
except AssertionError:
    print("3 squared was not 9")
try:
    assert square(-2) == 4
except AssertionError:
    print("-2 squared was not 4")
try:
    assert square(-3) == 9
except AssertionError:
    print("-3 squared was not 9")
try:
    assert square(-1) == 1
except AssertionError:
    print("-1 squared was not 1")
try:
    assert square(1) == 1
except AssertionError:
    print("1 squared was not 1")
try:
    assert square(0) == 0
except AssertionError:
    print("0 squared was not 0") """

from calculator import square

def test_positive():
    assert square(1) == 1
    assert square(2) == 4
    assert square(3) == 9

def test_negative():
    assert square(-2) == 4
    assert square(-3) == 9
    assert square(-1) == 1

def test_zero():
    assert square(0) == 0
      
def test_str():
    with pytest.raises(TypeError):
        square("cat")
      
      
      
    
if __name__ == "__main__":
    main()