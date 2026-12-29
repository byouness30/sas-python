# Bonus : Facture d’eau
# pour 25 m³, on paie 6 m³ à 2 DH, puis 14 m³ à 5 DH, puis 5 m³ à 8 DH. Vérifie aussi 6 (12.00) et 20 (82.00).
Volume = float(input("Volume (en m3) : "))          # 1. On demande le volume d'eau consommé et on le convertit en float
if Volume < 0:                                      # 2. On vérifie si le volume est valide (positif)
    print("Erreur : volume invalide")               # 3. Si ce n'est pas le cas, on affiche un message d'erreur
    exit()                                          # 4. On quitte le programme
elif Volume <= 6:                                   # 5. On vérifie si le volume est inférieur ou égal à 6 m³
    facture = Volume * 2                            # 6. Si c'est le cas, on calcule la facture à 2 DH par m³
elif Volume <= 20:                                  # 7. On vérifie si le volume est inférieur ou égal à 20 m³
    facture = 6 * 2 + (Volume - 6) * 5              # 8. Si c'est le cas, on calcule la facture pour les premiers 6 m³ à 2 DH et le reste à 5 DH
else:                                               # 9. Si le volume est supérieur à 20 m³
    facture = 6 * 2 + 14 * 5 + (Volume - 20) * 8    # 10. On calcule la facture pour les premiers 6 m³ à 2 DH, les suivants jusqu'à 20 m³ à 5 DH, et le reste à 8 DH 
print(f"Facture : {facture:.2f} DH")                # 11. On affiche la facture avec deux décimales     