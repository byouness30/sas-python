# Bonus : Signe de trois nombre
nbr_1 = float(input("entrez le premier nombre : "))             # 1. On demande le premier nombre et on le convertit en float
nbr_2 = float(input("entrez le deuxième nombre : "))            # 2. On demande le deuxième nombre et on le convertit en float
nbr_3 = float(input("entrez le troisième nombre : "))           # 3. On demande le troisième nombre et on le convertit en float
produit = nbr_1 * nbr_2 * nbr_3                                 # 4. On calcule le produit des trois nombres
if produit == 0:                                                # 5. On vérifie si le produit est égal à zéro
    print("Le produit est nul")                                 # 6. Si c'est le cas, on affiche que le produit est nul 
elif produit > 0:                                               # 7. Sinon, on vérifie si le produit est positif
    print("Le produit est positif")                             # 8. Si c'est le cas, on affiche que le produit est positif
else:                                                           # 9. Sinon, le produit est négatif  
    print("Le produit est négatif")                             # 10. On affiche que le produit est négatif