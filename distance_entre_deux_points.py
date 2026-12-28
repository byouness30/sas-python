# Importer le module math pour utiliser sqrt() et hypot()
import math

# math.sqrt() calcule la racine carree d'un nombre.
# math.pow() calcule la puissance d'un nombre.
# math.hypot() calcule la distance entre deux points dans un plan 2D.

# Demander les coordonnees du premier point
x1 = float(input("Entrez la coordonnee x1 du premier point: "))
y1 = float(input("Entrez la coordonnee y1 du premier point: "))

# Demander les coordonnees du deuxieme point
x2 = float(input("Entrez la coordonnee x2 du deuxieme point: "))
y2 = float(input("Entrez la coordonnee y2 du deuxieme point: "))

""" la distance entre deux points A(x1, y1) et B(x2, y2) est calculee avec la formule de Pythagore :
distance = sqrt(dx^2 + dy^2) / dx = x2 - x1 -- dy = y2 - y1"""

# Calculer la difference entre les coordonnees
dx = x2 - x1
dy = y2 - y1

# Premiere methode : utiliser la formule avec math.sqrt()
distance_1 = math.sqrt(dx ** 2 + dy ** 2)

# calculer la distance entre les deux points avec la formule de Pythagore
distance_2 = math.sqrt(pow(dx, 2) + pow(dy, 2))

# Deuxieme methode : utiliser math.hypot()
distance_3 = math.hypot(dx, dy)

# Afficher les resultats avec deux chiffres apres la virgule
print(f"La distance entre les deux points est: {distance_1:.2f}")
print(f"La distance entre les deux points est: {distance_2:.2f}")
print(f"La distance entre les deux points est: {distance_3:.2f}")
