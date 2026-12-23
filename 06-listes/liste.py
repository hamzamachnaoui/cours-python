courses = ["pain", "lait", "thé"]

print(courses[0])    # pain
print(courses[-1])   # thé (le dernier)
print(len(courses))  # 3

courses.append("menthe")
courses.remove("lait")
print(courses)

for article in courses:
    print("-", article)
