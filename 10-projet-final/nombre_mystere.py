import random

secret = random.randint(1, 100)
essais = 0

while True:
    essai = int(input("Ton nombre : "))
    essais = essais + 1
    if essai < secret:
        print("C'est plus !")
    elif essai > secret:
        print("C'est moins !")
    else:
        print(f"Bravo ! Trouvé en {essais} essais")
        break
