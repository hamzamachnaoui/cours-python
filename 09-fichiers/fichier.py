with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("Python : 16\n")
    f.write("Maths : 14\n")

with open("notes.txt", "r", encoding="utf-8") as f:
    for ligne in f:
        print(ligne.strip())
