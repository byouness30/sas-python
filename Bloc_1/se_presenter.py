prenom = input("Quel est ton prénom ? ")          # 1. input donne du texte : parfait pour un prénom

age = int(input("Quel est ton âge ? "))           # 2. input donne "22", int() convertit en nombre 22

print(f"Bonjour {prenom}, tu as {age} ans")       # 3. f-string : phrase avec les deux valeurs
