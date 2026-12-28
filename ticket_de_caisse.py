# Ticket de caisse

# saisie de l'article, du prix, de la quantite et de la remise en pourcentage
article = input("Article : ")
prix = float(input("Prix : "))
quantite = int(input("Quantite : "))
remise_pourcentage = float(input("Remise en % : "))

# Calcul du total:
total = prix * quantite

# Calcul de la remise :
remise = total * remise_pourcentage / 100

# Calcul du montant a payer :
montant_a_payer = total - remise

# Affichage du ticket de caisse :
print("+----------------------------+")
print("|        TICKET DE CAISSE    |")
print("+----------------------------+")
print(f"{quantite} x {article}")
print(f"Total : {total:.2f} DH")
print(f"Remise : {remise:.2f} DH")
print(f"Montant a payer : {montant_a_payer:.2f} DH")