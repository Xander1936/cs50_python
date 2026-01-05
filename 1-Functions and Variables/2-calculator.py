# Terminal: cd "path or directory name"
# Terminal: code calculator.py
# int() Transforms string into integers(-1,+1,-2,+2,0, 1)
x = int(input("What's x? "))
y = int(input("What's y? "))

#z = int(x) + int(y)

print(x + y)

# float() is a number with decimal point e.g. 1.2; 2.4

x = float(input("What's x? "))
y = float(input("What's y? "))

z = round(x + y)
# f format, {} takes the value of z; :, affiche les milliers 
print(f"{z:,}")

## round(number[, ndigits]); round ou arrondis
x = float(input("What's x? "))
y = float(input("What's y? "))

z = round(x / y, 2) # arrondi d'ordre 
# print(f"{z:.2f}") c'est la même chose que round()

print(z) 
