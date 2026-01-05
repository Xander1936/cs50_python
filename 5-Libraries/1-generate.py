# (04:51:45) to (06:09:15) 
# Lecture 4 - Libraries
# First import the libraries: 
# random, statistics, sys
import random

# random.choice() in a list
coin = random.choice(["heads", "tails", "hands", "legs"])
# Or u can write

#from random import choice
#coin = choice(["heads", "tails", "hands", "legs"])

# random.randint(a, b) 
# for numbers between the range of a and b (intervale [a, b])
number = random.randint(1, 10)

# random.shuffle(x) to shuffle elements of a list 
# -- mélanger, change l'ordre d'apparition 
# des éléments d'une liste
cards = ["jack", "queen", "king"]
random.shuffle(cards)
for card in cards:
    print(card)

print(coin)
print(number)
