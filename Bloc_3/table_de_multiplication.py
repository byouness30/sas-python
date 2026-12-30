# Table de multiplication :
n = int(input("Table de multiplication de : "))  # 1. On demande à l'utilisateur de saisir un nombre entier n et on le convertit en int
for i in range(1, 11):                            # 2. On utilise une boucle for pour parcourir les entiers de 1 à 10 (inclus)
    resultat = n * i                              # 3. On calcule le résultat de la multiplication de n par i
    print(f"{n} x {i} = {resultat}")              # 4. On affiche le résultat de la multiplication sous forme de phrase 
# Le programme affiche la table de multiplication de n de 1 à 10. Par exemple, si l'utilisateur saisit 5, le programme affichera :
# 5 x 1 = 5
# 5 x 2 = 10
# 5 x 3 = 15
# 5 x 4 = 20
# 5 x 5 = 25
# 5 x 6 = 30
# 5 x 7 = 35
# 5 x 8 = 40
# 5 x 9 = 45
# 5 x 10 = 50