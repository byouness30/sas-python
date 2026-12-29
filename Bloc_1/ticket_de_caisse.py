article = input("Article : ")                        # 1. Nom de l'article : du texte, pas de conversion
prix = float(input("Prix unitaire (DH) : "))         # 2. Prix en float : il peut être décimal (ex. 12.5 DH)
quantite = int(input("Quantité : "))                 # 3. Quantité en int : on compte des articles entiers
remise_pourcent = float(input("Remise (%) : "))      # 4. Pourcentage en float : il peut être décimal (ex. 7.5 %)

total = prix * quantite                              # 5. Total avant remise
remise = total * remise_pourcent / 100               # 6. Remise convertie en dirhams
a_payer = total - remise                             # 7. Ce que le client paie vraiment

print(f"Article : {article}")                        # 8. Affichage du ticket, montants il peuvent être en formatés avec 2 décimales
print(f"Total : {total:.2f} DH")
print(f"Remise : {remise:.2f} DH")
print(f"À payer : {a_payer:.2f} DH")