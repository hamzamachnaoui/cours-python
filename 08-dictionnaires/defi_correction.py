# Correction du défi : afficher tous les contacts, un par ligne
repertoire = {
    "Sara": "0600000001",
    "Yassine": "0600000002",
    "Amine": "0600000003",
}

print("--- Mes contacts ---")
for nom, numero in repertoire.items():
    print(f"{nom} : {numero}")
