reponses = {
    "salut": "Salut ! Ça va ?",
    "python": "Python, c'est mon langage préféré !",
    "blague": "Un bug ? Non, une fonctionnalité !",
}

prenom = input("Atlas : Comment tu t'appelles ? ")
print(f"Atlas : Enchanté {prenom} ! ('bye' pour quitter)")

def repondre(message):
    for mot in reponses:
        if mot in message:
            return reponses[mot]
    return f"Désolé {prenom}, je n'ai pas compris..."

while True:
    message = input(f"{prenom} : ").lower()
    if message == "bye":
        print(f"Atlas : À bientôt {prenom} !")
        break
    print("Atlas :", repondre(message))
