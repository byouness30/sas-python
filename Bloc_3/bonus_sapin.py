# Bonus Sapin :

hauteur = int(input("Hauteur : "))        # 1. On demande la hauteur du sapin et on la convertit en int
for i in range(1, hauteur + 1):           # 2. On répète pour chaque ligne, de 1 jusqu'à la hauteur
    espaces = " " * (hauteur - i)         # 3. On prépare les espaces pour centrer la ligne
    etoiles = "*" * (2 * i - 1)           # 4. On prépare les étoiles : 1, puis 3, puis 5, etc.
    print(espaces + etoiles)              # 5. On affiche la ligne : les espaces puis les étoiles

    
# Exemple : si hauteur = 4, le programme affiche :
#    *
#   ***
#  *****
# *******
#

