# bloc 2 : La notion Conditions

# Choisire avec if et else :

age = 18                       # 1. On définit une variable age avec la valeur 18
if age >= 18:
    print("Vous êtes majeur")  # 2. Si la condition est vraie, on exécute ce bloc
else:
    print("Vous êtes mineur")  # 3. Sinon, on exécute ce bloc


# Comparer avec "==", "<", ">", "<=", ">=", "!=" :

print(5 == 5)  # True
print(5 != 3)  # True

print(5 < 10 , 5 > 10)   # true false

print(5 <= 10, 18 >= 18)  # True True

# Plusieurs cas avec elif

note = 13
if note >= 14:
    print("Bien")
elif note >= 12:
    print("Passable")
else:
    print("non admis")    

# Deux Conditions  a la fois avec "and" et "or"
note = 15
print(note >= 0 and note <= 20)  # True
print(note < 0 or note > 20)     # False

# Tester autour du seuil
# Prediction avant execution : 17 mineur, 18 majeur, 19 majeur
print(17 >= 18) # False
print(18 >= 18) # True
print(19 >= 18) # True

# Exercice : demander un nombre à l'utilisateur et lui dire si c'est Pair ou Impair
# Tests : 0 pair, 7 impair, -4 pair

nombre = int(input("Donne moi un nombre : "))
if nombre % 2 == 0:
    print(f"le nombre {nombre} est pair")
else:
    print(f"le nombre {nombre} est impair")

# Exercice 3 : ordre des conditions
note = 16
if note >= 10:
    print("Admis")
elif note >= 14:
    print("Bien")
# Avec 16, Python entre dans la premiere condition vraie (>= 10)
# et ne teste jamais >= 14. Il faut donc mettre >= 14 en premier.



