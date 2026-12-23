# Le piège : input() renvoie toujours du texte
age = input("Ton âge ? ")
# print(age + 1)  # TypeError : texte + nombre

age = int(age)  # on convertit le texte en nombre
print(age + 1)
