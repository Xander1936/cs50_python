# (02:46:23) to (04:07:10) Lecture 2 - Loops
# Terminal: cd ..
# Terminal: cd "3-Loops"
# Terminal: code 1-cat.py

#i = 0
#while i < 3:
    #print("meow")
    #i += 1

#for i in [0, 1, 2]: replace the list
# [0, 1, 2] by "range" works only with integers never with string
#for i in range(2):
    #print("meow")

# \n veut dire "retour à la ligne"   
#print("meow\n" * 3, end="")

""" while True:
    n = int(input("What's n? "))
    if n > 0:
        break

for _ in range(n):
    print("meow") """
    
def main():
    number = get_number()
    meow(number)
    
def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 0:
            break
    return n

def meow(n):
    for _ in range(n):
        print("meow") #print(f"{n}")
        
main()
