reponses = {
    "salut": "Salut ! Ça va ?",
    "python": "Python, c'est mon langage préféré !",
    "blague": "Un bug ? Non, une fonctionnalité !",
}

print("Atlas : Salut ! ('bye' pour quitter)")

while True:
    message = input("Toi : ").lower()
    if message == "bye":
        print("Atlas : À bientôt !")
        break
    reponse = "Je n'ai pas compris..."
    for mot in reponses:
        if mot in message:
            reponse = reponses[mot]
    print("Atlas :", reponse)
