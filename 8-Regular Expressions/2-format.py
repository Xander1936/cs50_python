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

# name = input("What's your name? ").strip()
# if "," in name:
    # split(", ") means cut and replace by 
    # the coma and the space
    # last, first = name.split(", ")
    # name = f"{first} {last}"
# print(f"Hello, {name}.")

# ------------------------------------------------------

import re

name = input("What's your name? ").strip()
# matches := means matches true and equals to
if matches := re.search(r"^(.+), *(.+)$", name):
    name = matches.group(2) + " " + matches.group(1)
print(f"Hello, {name}.")