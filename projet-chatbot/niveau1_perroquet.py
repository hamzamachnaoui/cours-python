print("Atlas : Salut ! ('bye' pour quitter)")

while True:
    message = input("Toi : ")
    if message == "bye":
        print("Atlas : À bientôt !")
        break
    print("Atlas :", message)
