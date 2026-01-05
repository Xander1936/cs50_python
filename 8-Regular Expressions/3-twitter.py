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
# re.findall(pattern, string, flags=0)

# ------------------------------------------------------
# url = input("URL: ").strip()

# username = url.replace("https://twitter.com/", "")
# print(f"Username: {username}")

# -------------------------------------------------------
# import re

# url = input("URL: ").strip()
# (https|http) is equal to https?; means https or http 
# (www\.|)twitter\.com here we can use the vertical bar
# instead of the question mark; www\.| means www or nothing
# You can also use parentheses inside parentheses to make it more easier
# username = re.sub(r"^(https?://)?(www\.)?twitter\.com/", "", url)
# print(f"Username: {username}")
# En utilisant https://www.google.com/ dans re.sub() ceci 
# ne renvoie pas de username mais plutôt https://www.google.com/
# -------------------------------------------------------
import re

url = input("URL: ").strip()

# if matches := means if matches TRUE and equals to
# (?:) in (?:www\.) means you don't need to capture www\. which is optional 
# (.+)$ in \.com/(.+)$ means capture what's coming at the end 
# end is $
# re.IGNORECASE: IGNORE capital and lower cases
if matches := re.search(r"^https?://(?:www\.)?twitter\.com/([a-z0-9_]+)", url, re.IGNORECASE):
    print(f"Username:", matches.group(1))
