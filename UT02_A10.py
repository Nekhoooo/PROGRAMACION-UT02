"""Números primos y suma de dígitos"""

# Parte A: primos hasta n, con bucles anidados y sin saltos
n = int(input("Primos hasta: "))
for numero in range(2, n + 1):
    es_primo = True
    divisor = 2
    while divisor * divisor <= numero and es_primo:
        if numero % divisor == 0:
            es_primo = False
        divisor += 1
    if es_primo:
        print(numero, end=" ")
print()

# Parte B: suma y número de dígitos de un entero positivo
numero = int(input("Número entero positivo: "))
resto = numero
suma = 0
cifras = 0
while resto > 0:
    suma += resto % 10
    cifras += 1
    resto //= 10
print(numero, "tiene", cifras, "cifras, que suman", suma)