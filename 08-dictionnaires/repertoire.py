repertoire = {
    "Sara": "0600000001",
    "Yassine": "0600000002",
}

nom = input("Qui cherches-tu ? ")

if nom in repertoire:
    print(f"Numéro de {nom} : {repertoire[nom]}")
else:
    print("Contact introuvable")
    repertoire[nom] = input("Son numéro ? ")
    print("Contact ajouté !")

print(len(repertoire), "contacts")
