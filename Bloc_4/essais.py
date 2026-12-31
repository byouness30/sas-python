# Bloc 4 : Les fonctions

# 1. def définit la fonction, x est le paramètre, return renvoie le résultat.
def double(x):
    return x * 2

print(double(4))
print(double(10) + 1)

# 2. print affiche seulement, il ne renvoie rien.
def double_affiche(x):
    print(x * 2)

# return renvoie la valeur pour l'utiliser après.
def double_return(x):
    return x * 2

a = double_affiche(4)  # a vaut None
b = double_return(4)  # b vaut 8

print("a =", a)
print("b =", b, "b + 1 =", b + 1)

# 3. Une fonction peut renvoyer deux valeurs.
def prix_et_remise(prix):
    return prix, prix * 0.2

prix, remise = prix_et_remise(100)
print(prix, remise)

# 4. assert vérifie que le résultat est correct.
def double_(x):
    return x * 2

assert double_(0) == 0
assert double_(4) == 8
assert double_(-1) == -2
print("Tout va bien")

# Exercices guidés
# 1. double_affiche utilise print, donc elle ne renvoie rien : a vaut None.
# 2. assert double_(4) == 5 donne AssertionError, car le résultat est 8.
# 3. Mention d'une note : la fonction renvoie la mention.
def Mention(note):
    if note < 0 or note >= 20:
        return "Erreur : note invalide"
    elif note >= 16:
        return "Très bien"
    elif note >= 14:
        return "Bien"
    elif note >= 12:
        return "Assez bien"
    elif note >= 10:
        return "Passable"
    else:
        return "Non admis"

note = Mention(float(input("Note sur 20 : ")))
print(note)
