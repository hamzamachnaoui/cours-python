courses = []

while True:
    article = input("Article (ou fin) : ")
    if article == "fin":
        break
    courses.append(article)

print(f"{len(courses)} articles :")
for article in courses:
    print("-", article)
