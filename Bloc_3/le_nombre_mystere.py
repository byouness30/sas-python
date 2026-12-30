# Le nombre mystere :

nombre_secret = 37                                                      # 1. Le nombre secret a deviner
essais = 0                                                              # 2. On compte les essais, au debut 0
while True:                                                             # 3. Boucle qui continue jusqu'a trouver
    utulisateur_nombre = int(input("Ton nombre : "))                    # 4. On demande un nombre
    essais += 1                                                         # 5. Chaque nombre propose compte comme un essai
    if utulisateur_nombre != nombre_secret:                             # 6. Si ce n'est pas le bon nombre
        if utulisateur_nombre < nombre_secret:                          # 7. Si le nombre est plus petit
            print("Trop petit")
        else:                                                           # 8. Sinon, le nombre est plus grand
            print("Trop grand")
    else:                                                               # 9. Si c'est le bon nombre
        break                                                           # 10. On sort de la boucle
print(f"Bravo, trouvé en {essais} essais")                              # 11. On affiche le nombre d'essais

# Exemple : 50 donne "Trop grand", 20 donne "Trop petit", 37 donne "Bravo, trouvé en 3 essais".
