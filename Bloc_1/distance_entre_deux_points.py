import math                                       # 1. On charge le module math pour utiliser math.sqrt()

x1 = float(input("x1 = "))                        # 2. Coordonnées en float : elles peuvent être décimales (ex. 0.5)
y1 = float(input("y1 = "))
x2 = float(input("x2 = "))
y2 = float(input("y2 = "))

dx = x2 - x1                                      # 3. Écart horizontal entre les deux points
dy = y2 - y1                                      # 4. Écart vertical entre les deux points

distance = math.sqrt(dx**2 + dy**2)               # 5. Pythagore : racine carrée de dx² + dy²

print(f"La distance est de {distance:.2f} km.")   # 6. Affichage avec 2 décimales