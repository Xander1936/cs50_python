# mkdir test creates a new folder named test
# code test/test_hello.py creates a new test file
# code test/__init__.py

from hello import hello

def test_default():
    assert hello() == "Hello, world"
    
def test_argument():
    assert hello("Alexandre") == "Hello, Alexandre"