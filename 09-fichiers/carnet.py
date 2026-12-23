matiere = input("Matière : ")
note = input("Note : ")

with open("notes.txt", "a", encoding="utf-8") as f:
    f.write(f"{matiere} : {note}\n")

print("--- Mon carnet ---")
with open("notes.txt", "r", encoding="utf-8") as f:
    for ligne in f:
        print(ligne.strip())
