contact = {"nom": "Sara", "ville": "Rabat"}
print(contact["nom"])

contact["ville"] = "Fès"  # modifier
contact["age"] = 22       # ajouter

for cle, valeur in contact.items():
    print(cle, ":", valeur)

print(contact.get("tel", "inconnu"))
