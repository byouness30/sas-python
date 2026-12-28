# 1. Verifier les types avec type()
print(type(12))      # int : nombre entier
print(type("12"))    # str : texte
print(type(12.5))    # float : nombre decimal

# 2. Demander un nombre et afficher son double
# input() donne un texte, donc on utilise int() pour le convertir.
nombre = int(input("Entrez un nombre : "))
double = nombre * 2
print(f"Le double de {nombre} est {double}")

# 3. Echanger les valeurs de a et b
a = 1
b = 2

# On garde la valeur de a dans une variable temporaire.
t = a
a = b
b = t

print(f"a = {a}")  # a = 2
print(f"b = {b}")  # b = 1
