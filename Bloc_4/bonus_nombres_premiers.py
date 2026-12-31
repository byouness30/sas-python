# Bonus : les nombres premiers

# 1. Tester si n est premier.
def est_premier(n):
    if n < 2:
        return False
    for i in range(2, n - 1):
        if n % i == 0:  # reste 0 : n se divise par i
            return False
    return True

# 2. Compter les nombres premiers de 2 jusqu'à limite.
def compter_premiers(limite):
    compter = 0
    for i in range(2, limite + 1):  # +1 pour inclure limite
        if est_premier(i):
            compter = compter + 1
    return compter

# Tests
print(est_premier(97))        # True
print(est_premier(91))        # False (91 = 7 x 13)
print(compter_premiers(10))   # 4
print(compter_premiers(20))   # 8
