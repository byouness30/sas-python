# Bonus : les valeurs par défaut
# prix est obligatoire, remise = 0 et frais = 5 par défaut.

def calcul_total(prix, remise=0, frais=5):
    total = prix - remise + frais
    return float(total)  # float : 105 devient 105.0

# Tests
print(calcul_total(100))          # 105.0 (100 - 0 + 5)
print(calcul_total(100, 10))      # 95.0 (100 - 10 + 5)
print(calcul_total(200, frais=0)) # 200.0 (argument nommé)
