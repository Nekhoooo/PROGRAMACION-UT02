"""Triángulo de asteriscos y tablas de multiplicar"""

# Parte A: Triángulo

altura = int(input("Altura: "))

for fila in range(1, altura + 1):
    for columna in range(fila):
        print("*", end="")
    print()
print()

# Parte B: Tablas de multiplicar

for file in range(1, 11):
    print(f"Tabla del {file}")
    for column in range(1, 11):
        print(f"{file:2} x {column:3} = {file * column:4}")
    print()