secondes = int(input("Nombre de secondes : "))   # 1. Durée totale en secondes, nombre entier

heures = secondes // 3600          # 2. Combien d'heures entières ? 1 heure = 3600 secondes
reste = secondes % 3600            # 3. Ce qui reste après avoir enlevé les heures
minutes = reste // 60              # 4. Combien de minutes entières dans le reste ?
secondes_restantes = reste % 60    # 5. Ce qui reste après les minutes : les secondes finales
print(f"{heures} h {minutes:02d} min {secondes_restantes:02d} s")   # 6. Affichage formaté