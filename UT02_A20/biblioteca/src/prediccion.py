"""Préstamos de la biblioteca del instituto."""

codigo = "L7X42B"
suma = 0
for c in codigo:
    if c.isdigit():
        suma += int(c)
    elif c == "X":
        continue
    print(c, end="")
print(" ->", suma)

for dia in range(1, 15, 3):
    if dia % 5 == 0:
        print("Cerrado el día", dia)
        break
else:
    print("Ningún día cerrado")
print("Último día revisado:", dia)

retraso, multa = 0, 0.0
while multa < 2:
    retraso += 1
    multa += 0.25 if retraso <= 3 else 0.5
print(retraso, "días:", multa, "€")

for fila in range(1, 4):
    for col in range(fila):
        print("*" if col % 2 == 0 else "-", end="")
    print()

for dato in ("3", "cero", "0"):
    try:
        print("Copias:", 6 / int(dato))
    except ValueError:
        print("No es un número:", dato)
    except ZeroDivisionError as error:
        print("Error:", error)
    else:
        print("Préstamo correcto")
    finally:
        print("Fin de", dato)

libros = 5
prestados = libros + 2
assert prestados <= libros, f"prestados: {prestados}"
print("Inventario correcto")