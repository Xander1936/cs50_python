# (02:46:23) to (04:07:10) Lecture 2 - Loops
# Terminal: cd ..
# Terminal: cd "3-Loops"
# Terminal: code 3-mario.py

#for _ in range(3):
    #print("#")
    
""" def main():
    print_column(3)
    
def print_column(height):
    for _ in range(height):
        print("#")
        # or you can go with 
        #print("#\n" * height, end="")
        
main() """

""" def main():
    print_row(4)
    
def print_row(width):
    print("?" * width)
    
main() """

def main():
    print_square(3)
    
""" def print_square(size):
    # For each row in square
    for i in range(size):  
        # For each brick in row
        for j in range(size):   
            # Print brick
            print("#", end="")
        print() """

def print_square(size):
    for i in range(size):
        print_row(size)
        
def print_row(width):
    print("#" * width)
          
main()

