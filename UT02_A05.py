"""Suma de números hasta un 0"""

numero = int(input("Ingrese un numero: "))
# Le damos valor 0 a todas las variables para luego sumarlas con sus respectivos numeros
numero_leido = 0
numero_suma = 0
numero_positivo = 0

# Ya que el primer cero solo con el while no para el programa, añadimos un if para aquel
if numero == 0:
    print(f"Números leidos: {numero_leido}")
    print(f"Números sumados: {numero_suma}")
    print(f"Números positivos: {numero_positivo}")

else:
    numero_suma += numero

    if numero >= 1:
        numero_positivo += 1

    while not numero == 0:
        numero = int(input("Ingrese un numero: "))
        numero_leido += 1
        numero_suma += numero

        if numero >= 1:
            numero_positivo += 1

    print(f"Números leidos: {numero_leido}")
    print(f"Números sumados: {numero_suma}")
    print(f"Números positivos: {numero_positivo}")

# Si el primer número es 0, podrá pasar, ya que no estamos todavía dentro del bucle.
# Esto se puede solucionar facimente con una condicion.
