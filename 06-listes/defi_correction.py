# Correction du défi : trier la liste avant de l'afficher
courses = []

while True:
    article = input("Article (ou fin) : ")
    if article == "fin":
        break
    courses.append(article)

courses.sort()  # ordre alphabétique
print(f"{len(courses)} articles :")
for article in courses:
    print("-", article)
