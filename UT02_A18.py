"""Muestra la temperatura mínima (contiene un error)."""

dias = int(input("Número de días: "))
minima = 0
dia = 1

while dia <= dias:
    temperatura = float(input(f"Día {dia}: "))
    if dia == 1 or temperatura < minima:
        minima = temperatura
    dia += 1
print("Temperatura mínima:", minima)