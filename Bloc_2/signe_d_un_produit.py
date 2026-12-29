# Signe d’un produit
premier_nombre = float(input("entrez le premier nombre : "))    # 1. On demande le premier nombre et on le convertit en float
deuxieme_nombre = float(input("entrez le deuxième nombre : "))  # 2. On demande le deuxième nombre et on le convertit en float
produit = premier_nombre * deuxieme_nombre                      # 3. On calcule le produit des deux nombres
if produit == 0:                                                # 4. On vérifie si le produit est égal à zéro
    print("Le produit est nul")                                 # 5. Si c'est le cas, on affiche que le produit est nul    
elif produit > 0:                                               # 6. Sinon, on vérifie si le produit est positif
    print("Le produit est positif")                             # 7. Si c'est le cas, on affiche que le produit est positif    
else:                                                           # 8. Sinon, le produit est négatif
    print("Le produit est négatif")                             # 9. On affiche que le produit est négatif
