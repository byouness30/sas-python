"""
Correction Bloc 1 - Lundi 28 decembre 2026
Variables, types et affichage

Ce fichier regroupe :
1. Les exemples de la notion
2. Correction : Se presenter
3. Correction : Distance entre deux points
"""

import math


# ============================================================
# 1. VARIABLES ET TYPES
# ============================================================

prenom = "Youness"       # str : texte
age = 23                 # int : nombre entier
taille = 1.75            # float : nombre decimal
est_etudiant = True      # bool : True ou False
valeur_vide = None       # None : aucune valeur

print(type(prenom))       # <class 'str'>
print(type(age))          # <class 'int'>
print(type(taille))       # <class 'float'>
print(type(est_etudiant)) # <class 'bool'>
print(type(valeur_vide))  # <class 'NoneType'>


# ============================================================
# 2. AFFICHAGE AVEC PRINT()
# ============================================================

# Avec des virgules : print ajoute automatiquement des espaces.
print("Bonjour", prenom, "tu as", age, "ans")

# Avec concatenation : il faut convertir age en texte avec str().
message = "Bonjour " + prenom + " tu as " + str(age) + " ans"
print(message)

# Avec une f-string : methode simple et lisible.
print(f"Bonjour {prenom}, tu as {age} ans")


# ============================================================
# 3. OPERATEURS
# ============================================================

a = 17
b = 5

print("Addition :", a + b)        # 22
print("Soustraction :", a - b)    # 12
print("Multiplication :", a * b)  # 85
print("Division :", a / b)        # 3.4
print("Division entiere :", a // b)  # 3
print("Reste :", a % b)           # 2
print("Puissance :", a ** b)      # 1419857

# Les parentheses changent la priorite du calcul.
print((2 + 3) * 4)  # 20
print(2 + 3 * 4)    # 14


# ============================================================
# 4. CONVERSIONS
# ============================================================

# input() retourne toujours un texte (str).
# int() convertit un texte en nombre entier.
# float() convertit un texte en nombre decimal.
# str() convertit une valeur en texte.

nombre_texte = "42"
nombre = int(nombre_texte)
print(nombre + 8)  # 50

prix_texte = "19.99"
prix = float(prix_texte)
print(prix * 2)  # 39.98

age_texte = str(age)
print("Age en texte :", age_texte)


# ============================================================
# 5. CORRECTION - SE PRESENTER
# ============================================================

prenom = "Amine"
age = 22
ville = "Agadir"
moyenne = 14.5

print(
    f"Je m'appelle {prenom}, j'ai {age} ans, "
    f"j'habite a {ville} et ma moyenne est de {moyenne}."
)

# Version avec saisie utilisateur :
# prenom = input("Entrez votre prenom : ")
# age = int(input("Entrez votre age : "))
# ville = input("Entrez votre ville : ")
# moyenne = float(input("Entrez votre moyenne : "))
# print(
#     f"Je m'appelle {prenom}, j'ai {age} ans, "
#     f"j'habite a {ville} et ma moyenne est de {moyenne}."
# )


# ============================================================
# 6. CORRECTION - DISTANCE ENTRE DEUX POINTS
# ============================================================

# Premier test : A(1, 2) et B(4, 6)
x1 = 1
y1 = 2
x2 = 4
y2 = 6

dx = x2 - x1
dy = y2 - y1
distance = math.sqrt(dx ** 2 + dy ** 2)

print(f"Distance : {distance}")       # Distance : 5.0
print(f"Distance : {distance:.2f}")   # Distance : 5.00

# Deuxieme test : A(0, 0) et B(3, 4)
x1 = 0
y1 = 0
x2 = 3
y2 = 4

dx = x2 - x1
dy = y2 - y1
distance = math.sqrt(dx ** 2 + dy ** 2)

print(f"Distance : {distance}")       # Distance : 5.0
print(f"Distance : {distance:.2f}")   # Distance : 5.00

# Autre methode avec math.hypot() :
distance_hypot = math.hypot(dx, dy)
print(f"Distance avec hypot : {distance_hypot:.2f}")

# Version avec saisie utilisateur :
# x1 = float(input("Entrez x1 : "))
# y1 = float(input("Entrez y1 : "))
# x2 = float(input("Entrez x2 : "))
# y2 = float(input("Entrez y2 : "))
# dx = x2 - x1
# dy = y2 - y1
# distance = math.sqrt(dx ** 2 + dy ** 2)
# print(f"Distance : {distance:.2f}")


# ============================================================
# 7. POINTS IMPORTANTS POUR LE QUIZ
# ============================================================

print(type(25))      # int
print(type(25.0))    # float
print(type("25"))    # str
print(type(True))    # bool
print(7 / 2)         # 3.5
print(7 // 2)        # 3
print(17 % 5)        # 2
print(2 ** 3)        # 8
print(math.sqrt(16)) # 4.0


# ============================================================
# 8. CORRECTION - TICKET DE CAISSE
# ============================================================

# Exemple : Cahier, prix 12.5, quantite 3, remise 10%
article = "Cahier"
prix = 12.5
quantite = 3
remise_pourcentage = 10

total = prix * quantite
remise = total * remise_pourcentage / 100
montant_a_payer = total - remise

print(f"{quantite} x {article}")
print(f"Total : {total:.2f} DH")              # 37.50 DH
print(f"Remise : {remise:.2f} DH")            # 3.75 DH
print(f"Montant a payer : {montant_a_payer:.2f} DH")  # 33.75 DH

# Version avec saisie utilisateur :
# article = input("Article : ")
# prix = float(input("Prix : "))
# quantite = int(input("Quantite : "))
# remise_pourcentage = float(input("Remise en % : "))
# total = prix * quantite
# remise = total * remise_pourcentage / 100
# montant_a_payer = total - remise
# print(f"{quantite} x {article}")
# print(f"Total : {total:.2f} DH")
# print(f"Remise : {remise:.2f} DH")
# print(f"Montant a payer : {montant_a_payer:.2f} DH")


# ============================================================
# 9. BONUS - DUREE
# ============================================================

# Convertir 3725 secondes en heures, minutes et secondes.
duree_secondes = 3725

heures = duree_secondes // 3600
reste = duree_secondes % 3600
minutes = reste // 60
secondes = reste % 60

print(f"{heures} h {minutes:02d} min {secondes:02d} s")  # 1 h 02 min 05 s

# Version avec saisie utilisateur :
# duree_secondes = int(input("Duree en secondes : "))
# heures = duree_secondes // 3600
# reste = duree_secondes % 3600
# minutes = reste // 60
# secondes = reste % 60
# print(f"{heures} h {minutes:02d} min {secondes:02d} s")


# ============================================================
# 10. BONUS - RENDRE LA MONNAIE
# ============================================================

# Rendre 87 DH avec le moins de billets et pieces.
montant = 87

billets_50 = montant // 50
reste = montant % 50

billets_20 = reste // 20
reste = reste % 20

billets_10 = reste // 10
reste = reste % 10

pieces_5 = reste // 5
reste = reste % 5

pieces_2 = reste // 2
pieces_1 = reste % 2

print(f"50 DH : {billets_50}")  # 1
print(f"20 DH : {billets_20}")  # 1
print(f"10 DH : {billets_10}")  # 1
print(f"5 DH : {pieces_5}")     # 1
print(f"2 DH : {pieces_2}")     # 1
print(f"1 DH : {pieces_1}")     # 0

