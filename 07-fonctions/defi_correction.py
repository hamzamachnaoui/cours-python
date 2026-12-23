# Correction du défi : gérer la division par zéro
def calculer(a, op, b):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            return "impossible de diviser par zéro"
        return a / b
    else:
        return "opération inconnue"

a = float(input("Nombre 1 : "))
op = input("Opération (+ - * /) : ")
b = float(input("Nombre 2 : "))
print("Résultat :", calculer(a, op, b))
