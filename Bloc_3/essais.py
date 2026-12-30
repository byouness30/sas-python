# bloc 2 : la notion de Boucles 

# Répéter avec for :

for n in range(1, 4):       # 1. On définit une boucle for qui va répéter le bloc de code pour n allant de 1 à 3
    print("tour", n)        # 2. On affiche le numéro du tour de boucle
# Le programme va afficher "tour 1", "tour 2" et "tour 3" car la boucle for s'arrête lorsque n devient égal à 4.

# Calculer un total :

total = 0                               # 1. On initialise une variable total à 0
for n in range(1,4):                    # 2. On définit une boucle for qui va répéter le bloc de code pour n allant de 1 à 3
    total = total + n                   # 3. On ajoute n à total à chaque tour de boucle
    print("tour", n, "total", total)    # 4. On affiche le numéro du tour de boucle et la valeur actuelle de total
# premier tour : n = 1, total = 0 + 1 = 1
# deuxième tour : n = 2, total = 1 + 2 = 3
# troisième tour : n = 3, total = 3 + 3 = 6

# Répéter avec while :

n = 1                           # 1. On initialise une variable n à 1
while n <= 3:                   # 2. Tant que n est inférieur ou égal à 3
    n = n + 1                   # 3. On incrémente n de 1
print("n à la sortie :", n)     # 4. On affiche la valeur de n à la sortie de la boucle
# Le programme va afficher "n à la sortie : 4" car la boucle while s'arrête lorsque n devient supérieur à 3.

# Sauter un tour ou sortir :
 
for n in range(1, 8):         # 1. On définit une boucle for qui va répéter le bloc de code pour n allant de 1 à 7
    if n == 3:                # 2. Si n est égal à 3, on saute le reste du bloc de code et on passe au tour suivant
        continue              # 3. Sinon, on affiche la valeur de n
    if n == 6:                # 4. Si n est égal à 6, on sort de la boucle
        break                 # 5. Sinon, on affiche la valeur de n
    print(n)                  # 6. On affiche la valeur de n à chaque tour de boucle, sauf pour n = 3 et n = 6
# Le programme va afficher les nombres 1, 2, 4, 5 et s'arrêter avant d'afficher 6.

# Exercices guidés :

# 1. Pour l’exemple du total, écris sur papier la valeur de n et de total à chaque tour, avant de lancer le code.

total = 0                               # le total est initialisé à 0      
for n in range(1,4):                    # la boucle va répéter le bloc de code pour n allant de 1 à 3
    total = total + n                   # on ajoute n à total à chaque tour de boucle
    print("tour", n, "total", total)    # 4. On affiche le numéro du tour de boucle et la valeur actuelle de total
# premier tour : n = 1, total = 0 + 1 = 1
# deuxième tour : n = 2, total = 1 + 2 = 3
# troisième tour : n = 3, total = 3 + 3 = 6 

# Dans l’exemple du while, enlève n = n + 1. Que va-t-il se passer ? Essaie, puis arrête le programme avec Ctrl+C.

n = 1                           # 1. On initialise une variable n à 1
while n <= 3:                   # 2. Tant que n est inférieur ou égal à 3
    pass                        # 3. On ne fait rien
print("n à la sortie :", n)     # 4. On affiche la valeur de n à la sortie de la boucle
# Le programme va tourner indéfiniment car n ne sera jamais incrémenté et restera toujours inférieur ou égal à 3.
# on peut arrêter le programme avec Ctrl+C pour sortir de la boucle infinie.
# pour éviter ce genre de problème, il est important de toujours vérifier que la condition de sortie de la boucle sera atteinte à un moment donné.

# 3. De 1 à 10 : saute 4 avec continue et arrête-toi à 8 avec break. Écris ce qui va s’afficher avant de lancer

for n in range(1, 11):         # 1. On définit une boucle for qui va répéter le bloc de code pour n allant de 1 à 10
    if n == 4:                 # 2. Si n est égal à 4, on saute le reste du bloc de code et on passe au tour suivant
        continue               # 3. Sinon, on affiche la valeur de n
    if n == 8:                 # 4. Si n est égal à 8, on sort de la boucle
        break                  # 5. Sinon, on affiche la valeur de n
    print(n)                   # 6. On affiche la valeur de n à chaque tour de boucle, sauf pour n = 4 et n = 8
# Le programme va afficher les nombres 1, 2, 3, 5, 6, 7 et s'arrêter avant d'afficher 8.

# Avec while True, demande un mot encore et encore, jusqu’à ce que l’on tape « stop ». Sors avec break.
while True:                                                             # 1. On définit une boucle while qui va répéter le bloc de code indéfiniment
    mot = input("Entrez un mot (ou tapez 'stop' pour quitter) : ")      # 2. On demande à l'utilisateur d'entrer un mot
    if mot == "stop":                                                   # 3. Si le mot entré est "stop", on sort de la boucle avec break
        break                                                           # 4. Sinon, on affiche le mot entré par l'utilisateur
    print("Vous avez entré :", mot)                                     # 5. On affiche le mot entré par l'utilisateur