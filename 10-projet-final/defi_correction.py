# Correction du défi final : 7 essais maximum
import random

secret = random.randint(1, 100)
essais = 0
MAX_ESSAIS = 7

while essais < MAX_ESSAIS:
    essai = int(input(f"Essai {essais + 1}/{MAX_ESSAIS} : "))
    essais = essais + 1
    if essai < secret:
        print("C'est plus !")
    elif essai > secret:
        print("C'est moins !")
    else:
        print(f"Bravo ! Trouvé en {essais} essais")
        break
else:
    # le else d'un while s'exécute si la boucle se termine sans break
    print(f"Perdu ! Le nombre était {secret}")
