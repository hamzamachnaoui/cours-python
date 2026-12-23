# Correction du défi : la table à l'envers, de 10 à 1
n = int(input("Quelle table ? "))

for i in range(10, 0, -1):  # de 10 à 1, en reculant de 1
    print(f"{n} x {i} = {n * i}")
