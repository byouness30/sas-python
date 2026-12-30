# Somme de 1 à n :
n = int(input("N : "))                  # 1. On demande à l'utilisateur de saisir un nombre entier n et on le convertit en int
somme = 0                               # 2. On initialise une variable somme à 0
for i in range(1, n + 1):               # 3. On utilise une boucle for pour parcourir les entiers de 1 à n (inclus)
    somme = somme + i                   # 4. On ajoute chaque entier de 1 à n à la variable somme
print(f"La somme tu as bout de {n} jours est : {somme} DH")  # 5. On affiche le résultat final de la somme
# Le programme calcule la somme des entiers de 1 à n et affiche le résultat. Par exemple, si l'utilisateur saisit 5, le programme affichera "La somme tu as bout de 5 jours est : 15 DH" car 1 + 2 + 3 + 4 + 5 = 15.