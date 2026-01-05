# int() transforme 
# la valeur introduite en chiffres
# strip() enlève l'espace à gauche et à droite

m = int(input("m: ").strip())

c = 300000000

E = m * pow(c, 2) # m * (c**2)

# {E} retourne la valeur stockée dans la variable E
print(f"E: {E}")
