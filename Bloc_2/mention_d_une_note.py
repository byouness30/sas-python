# Mention d’une note
note = float(input("Note sur 20 : "))  # 1. On demande la note sur 20 et on la convertit en float
if note < 0 or note >= 20:               # 2. On vérifie si la note est valide (entre 0 et 20)
    print("Erreur : note invalide")     # 3. Si ce n'est pas le cas, on affiche un message d'erreur
    exit()                              # 4. On quitte le programme
elif note >= 16:                        # 5. On vérifie si la note est supérieure ou égale à 16
    print("Très bien")
elif note >= 14:                        # 6. On vérifie si la note est supérieure ou égale à 14
    print("Bien")
elif note >= 12:                        # 7. On vérifie si la note est supérieure ou égale à 12
    print("Assez bien")
elif note >= 10:                        # 8. On vérifie si la note est supérieure ou égale à 10
    print("Passable")
else:                                   # 9. Si aucune des conditions précédentes n'est remplie
    print("Non admis")
