montant = int(input("Montant à rendre (DH) : "))   # 1. Montant entier en dirhams

billets_50 = montant // 50     # 2. Combien de billets de 50 dans le montant ?
reste = montant % 50           # 3. Ce qui reste après les billets de 50

billets_20 = reste // 20       # 4. Combien de billets de 20 dans le reste ?
reste = reste % 20             # 5. Nouveau reste

pieces_10 = reste // 10        # 6. Même logique pour 10
reste = reste % 10

pieces_5 = reste // 5          # 7. Puis pour 5
reste = reste % 5

pieces_2 = reste // 2          # 8. Puis pour 2
reste = reste % 2

pieces_1 = reste               # 9. Ce qui reste à la fin, ce sont des pièces de 1

print(f"50 DH : {billets_50}")   # 10. Affichage du détail, une valeur par ligne
print(f"20 DH : {billets_20}")
print(f"10 DH : {pieces_10}")
print(f"5 DH : {pieces_5}")
print(f"2 DH : {pieces_2}")
print(f"1 DH : {pieces_1}")