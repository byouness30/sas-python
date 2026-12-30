# Bonus Suite de Syracuse :

nombre = int(input("Nombre de départ : "))    # 1. On demande le nombre de départ et on le convertit en int
etapes = 0                                    # 2. On commence le compteur d'étapes à 0
maximum = nombre                              # 3. Au début, le plus grand nombre est le nombre de départ
while nombre != 1:                            # 4. On répète tant que le nombre n'est pas égal à 1
    if nombre % 2 == 0:                       # 5. Si le nombre est pair...
        nombre = nombre // 2                  # 6. ...on le divise par 2 (division entière)
    else:                                     # 7. Sinon, le nombre est impair...
        nombre = nombre * 3 + 1               # 8. ...on le multiplie par 3 et on ajoute 1
    etapes += 1                               # 9. On compte une étape de plus
    if nombre > maximum:                      # 10. Si le nouveau nombre est plus grand que le maximum...
        maximum = nombre                      # 11. ...il devient le nouveau maximum
print(f"{etapes} étapes, maximum {maximum}")  # 12. On affiche le nombre d'étapes et le maximum

# Exemple : si le nombre de départ est 6, la suite est 6 -> 3 -> 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1,
# donc le programme affiche "8 étapes, maximum 16".
