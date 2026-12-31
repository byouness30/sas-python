# Bloc 4 : Le taxi en fonction

def prix_course(compteur, heure):
    if compteur < 0:
        return "Erreur : prix invalide"
    elif heure < 0 or heure > 23:
        return "Erreur : heure invalide"
    elif 0 <= heure < 6 or 20 <= heure <= 23:  # la nuit : +50 %
        return compteur * 1.5
    else:
        return compteur

# Tests
assert prix_course(10, 19) == 10
assert prix_course(10, 20) == 15
assert prix_course(10, 5) == 15
assert prix_course(10, 6) == 10
assert prix_course(-5, 10) == "Erreur : prix invalide"
assert prix_course(10, 24) == "Erreur : heure invalide"
