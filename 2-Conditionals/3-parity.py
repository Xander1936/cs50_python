# Conditionals: 01:50:24 to 02:46:23
#Terminal: cd "2-Conditionals"
# Terminal: Code parity.py
# != means not equal to 
# Terminal: code parity.py
# Data types: str(string), int(integers), float(decimals), bool

#x = int(input("What's x? "))
#if x % 2 == 0:
    #print("Even")
#else:
    #print("Odd")


def main():
    x = int(input("What's x? "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")

def is_even(n):
    #if n % 2 == 0:
        #return True
    #else:
        #return False
    return n % 2 == 0 # or: True if n % 2 == 0 else False

main()


    