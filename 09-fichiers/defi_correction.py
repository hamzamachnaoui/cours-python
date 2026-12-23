# Correction du défi : calculer la moyenne des notes du carnet
total = 0
nombre = 0

with open("notes.txt", "r", encoding="utf-8") as f:
    for ligne in f:
        matiere, note = ligne.strip().split(" : ")  # "Maths : 14" -> "Maths", "14"
        total = total + float(note)
        nombre = nombre + 1

if nombre > 0:
    print(f"Moyenne : {total / nombre:.2f} sur {nombre} notes")
else:
    print("Le carnet est vide")
