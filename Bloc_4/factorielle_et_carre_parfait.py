# Bonus : factorielle et carré parfait

# 1. Factorielle : produit de 1 jusqu'à n. Exemple : 5! = 120.
def factorielle(n):
    result = 1  # on commence à 1, pas à 0
    for i in range(1, n + 1):  # +1 pour inclure n
        result = result * i
    return result  # factorielle(0) vaut 1

# 2. Carré parfait : nombre = racine x racine. Exemple : 49 = 7 x 7.
def est_carre_parfait(nombre):
    if nombre < 0:
        return False
    racine = int(nombre ** 0.5)  # ** 0.5 = racine carrée
    return racine * racine == nombre

# Tests
print(factorielle(0))         # 1
print(factorielle(5))         # 120
print(est_carre_parfait(49))  # True
print(est_carre_parfait(50))  # False
