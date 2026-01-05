# (08:32:32) - (10:37:35) Lecture 7 - Regular Expressions 
# Regular Expressions or Regexes 
# Patterns are used to match for some kind of data
# Regexes official documentation : 
# docs.python.org/3/library/re.html
# re.search(pattern, string, flags=0)

# . any character except a newline
# * 0 or more repetitions (characters)
# + 1 or more repetitions (characters)
# ? 0 or 1 repetition
# {m} m repetitions
# {m,n} m-n repetitions
# ^ matches the start of the string

# $ matches the end of the string 
# or just before the newline at the end 
# of the string

# [] set of characters
# [^] complementing the set 
# [^] (means everything except these characters) 

# strip() is to remove white spaces before and after a string
# email = input("What's your email? ").strip()

# \d decimal digit
# \D not a decimal digit
# \s whitespace characters
# \S not a whitespace character
# \w word character as letters
# ...as well as numbers and underscore
# \W not a word character
# A|B or (A|B) either A or B -- | means or
# (...) a group
# (?:...) non-capturing version
# re.IGNORECASE
# re.MULTILINE
# re.DOTALL

# ------------------------------------------------------
""" if "@" in email and "." in email:
    print("Valid")
else:
    print("Invalid") """

# email = input("What's your email? ").strip()

# split() cut the strings    
#username, domain = email.split("@")

#if username and "." in domain:
    #print("Valid")
#else:
    #print("Invalid")
    
""" email = input("What's your email? ").strip()

username, domain = email.split("@")

if username and domain.endswith(".edu"):
    print("Valid")
else:
    print("Invalid")  """
# ------------------------------------------------

import re

# You can use input().lower or email.lower() or email, re.IGNORECASE
email = input("What's your email? ").strip()
# r"" means "raw character";
# \ is a scape character means find and match .edu characters literally
# ^ matches the start of the string
# $ matches the end of the string 
# or just before the newline at the end of the string 
# [] set of characters
# [^] complementing the set 
# [^] (means any character except these characters)
# if re.search(r"^[^@]+@[^@]+\.edu$", email):
# if re.search(r"^[a-zA-Z0-9_]+@[a-zA-Z0-9_]+\.edu$", email):
# \w means word characters - alphanumeric
# ? means 0 or 1 repetitions: 
# ? après @ prend en compte le sous-domaine et le nom de domaine
if re.search(r"^(\w|\s)+@(\w+\.)?\w+\.(com|edu|gov|net|org|fr)$", email, re.IGNORECASE):
    print("Valid")
else:
    print("Invalid")
