# (04:07:10) to (04:51:45) Lecture 3 - Exceptions  
# SyntaxError, ValueError, OneTimeError, NameError
# ValueError if x is str not number
# Use try, except, raise and catch to avoid Errors

def main():
    x = get_int("What's x? ")
    print(f"x is {x}.")    
    
def get_int(prompt):
    while True:
        try:
            # return breaks a loop and gives a value
            return int(input(prompt))
        except ValueError:
            # print("x is not an integer.")
            pass
        # else (else statement) here helps 
        # to solve the problem of the NameError
        else:
            break        

main()