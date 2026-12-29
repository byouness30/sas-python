# 1. Verifier les types avec type()
print(type(12))      # <class 'int'>   : nombre entier, sans guillemets
print(type("12"))    # <class 'str'>   : texte, parce qu'il y a des guillemets
print(type(12.5))    # <class 'float'> : nombre décimal, avec un point

# 2. Demander un nombre et afficher son double
nombre = int(input("Entre un nombre : "))   # input donne "5", int() convertit en nombre 5
double = nombre * 2                          # vrai calcul : 5 * 2 = 10
print(f"Le double de {nombre} est {double}.")

# 3. Echanger les valeurs de a et b
a = 1
b = 2

temp = a   # 1. On garde l'ancienne valeur de a dans temp (temp = 1)
a = b      # 2. a reçoit la valeur de b (a = 2), rien n'est perdu car 1 est dans temp
b = temp   # 3. b reçoit l'ancienne valeur de a, gardée dans temp (b = 1)

print(a, b)   # affiche : 2 1
