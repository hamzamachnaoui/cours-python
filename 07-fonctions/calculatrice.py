def calculer(a, op, b):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        return a / b
    else:
        return "opération inconnue"

a = float(input("Nombre 1 : "))
op = input("Opération (+ - * /) : ")
b = float(input("Nombre 2 : "))
print("Résultat :", calculer(a, op, b))
