# Functions, Variables: 00:04:48 to 01:50:24
# docs.python.org/3/library/functions.html
# #Comment are Pseudocode: """ Multiline comment """
# print(*objects, sep=' ' or separator, end='\n' means new line, file=sys.stdout, flush=False)
# Ask user for their name --- in one line
name = input("What's your name? ").strip().title()

#Split user's name into first name and last name
first, last = name.split(" ")
# strip() removes whitespace 
# left and the right from a string(str); 
# not in between  
#name = name.strip()
# Capitalize the first letter of the user's name
#name = name.capitalize()

#name = name.title()
#print("Hello,", name + ".")
#f here means format to special string.
#print(f"Hello, {name}.")
print(f"Hello, {first}.")