"""Calculadora real de cuatro operaciones"""

num_1 = float(input("Primer número: ").replace(",", "."))
operador = input("(+ - * /): ")
num_2 = float(input("Segundo número: ").replace(",", "."))


if num_2 == 0.0 and operador == "/": #No se ejecutara el programa si se intenta dividir entre 0
    print("No se puede dividir entre cero")
else:
    match operador:
        case "+":
            resultado = num_1 + num_2
        case "-":
            resultado = num_1 - num_2
        case "*" | "x":
            resultado = num_1 * num_2
        case "/":
            resultado = num_1 / num_2
        case _:
            print("Operador erróneo:", operador)
    print(f"Resultado: {resultado:.2f}".replace(".", ","))