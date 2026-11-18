# Épisode 2 : Les variables
prenom = "Hamza"   # texte (str) → entre guillemets
age = 25           # nombre entier (int) → sans guillemets

print(prenom)      # affiche le CONTENU : Hamza
print(age)         # 25
print("prenom")    # avec guillemets → affiche le MOT : prenom

# Changer la valeur d'une variable
age = age + 1      # 1) calcule 25 + 1   2) range 26 dans age
print(age)         # 26

# Connaître le type d'une valeur
print(type(prenom))  # <class 'str'>
print(type(age))     # <class 'int'>
print(type(1.75))    # <class 'float'>
print(type(True))    # <class 'bool'>
