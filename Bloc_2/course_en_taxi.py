# Course en taxi 
prix_au_compteur = float(input("Prix au compteur : "))      # 1. On demande le prix au compteur et on le convertit en float
heure = int(input("Heure (0 à 23) : "))                     # 2. On demande l'heure et on la convertit en int
if prix_au_compteur < 0:                                    # 3. On vérifie si le prix au compteur est valide (positif)
    print("Erreur : prix invalide")                                  # 4. Si ce n'est pas le cas, on affiche un message d'erreur
    exit()                                                  # 5. On quitte le programme
elif heure < 0 or heure > 23:                               # 3. On vérifie si l'heure est valide (entre 0 et 23)
    print("Erreur : heure invalide")                                 # 4. Si ce n'est pas le cas, on affiche un message d'erreur
    exit()                                                  # 5. On quitte le programme
elif 0 <= heure < 6 or 20 <= heure <= 23:                   # 6. On vérifie si l'heure est entre 0 et 6 ou entre 20 et 23
    prix_au_compteur *= 1.5                                 # 7. Si c'est le cas, on applique une majoration de 50%
else:
    prix_au_compteur = prix_au_compteur                     # 8. Sinon, on garde le prix au compteur tel quel
print(f"Le prix final est de {prix_au_compteur:.2f} DH")    # 9. On affiche le prix final