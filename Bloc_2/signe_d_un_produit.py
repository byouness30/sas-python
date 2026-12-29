# Signe d’un produit
premier_nombre = float(input("entrez le premier nombre : "))    # 1. On demande le premier nombre et on le convertit en float
deuxieme_nombre = float(input("entrez le deuxième nombre : "))  # 2. On demande le deuxième nombre et on le convertit en float
if premier_nombre == 0 or deuxieme_nombre == 0:                  # 3. On vérifie si l'un des deux nombres est égal à zéro
    print("Le produit est nul")                                 # 4. Si c'est le cas, on affiche que le produit est nul
elif premier_nombre > 0 and deuxieme_nombre > 0:                  # 5. Sinon, on vérifie si les deux nombres sont positifs
    print("Le produit est positif")                             # 6. Si c'est le cas, on affiche que le produit est positif
else:                                                           # 7. Sinon, le produit est négatif
    print("Le produit est négatif")                             # 8. On affiche que le produit est négatif  
