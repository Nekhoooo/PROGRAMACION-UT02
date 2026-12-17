"""Bucles sin continue ni break"""

# Parte A

CLAVE = "python26"

intentos = 0
texto = input("Ingrese la clave: ")

# Mientras el texto del usuario no sea la contraseña, el programa no dejará avanzar

while texto != CLAVE:
    print("Clave incorrecta.")
    intentos += 1
    texto = input("Ingrese la nuevamente clave: ")
print(f"Acceso concedido en {intentos} intentos.")


# Parte A (2)

numero = int(input("Número (mayor que 1): "))
divisor = 2  #Se encargará de comprobar si número

while divisor <= numero and numero % divisor != 0:
    divisor += 1
if divisor <=numero:
    print(f"Menor divisor: {divisor}")


# Parte B

# Bucle 1
for n in range(1,8):
    if n % 2 == 0:
        continue
    print(n, end="")
print()

# Si el numero es par, no lo mostrará


# Bucle 2
total = 0
for n in range(1,6):
    if n == 3:
        continue
    total += n
print(f"Total: {total}")

# Se sumarán todos los números excepto el 3


# Bucle 3
consonantes = 0
for letras in "programa":
    if letras == "aeiou":
        continue
    consonantes += 1
print(f"Consonantes: {consonantes}")

# Contará solo los consonantes y evitará sumar las vocales