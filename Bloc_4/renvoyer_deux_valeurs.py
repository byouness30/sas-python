# Bloc 4 : Renvoyer deux valeurs

def calculation(a, b):
    somme = a + b
    difference = a - b
    return somme, difference  # renvoyer les deux valeurs

# Tests
assert calculation(12, 5) == (17, 7)
assert calculation(5, 12) == (17, -7)

somme, difference = calculation()
