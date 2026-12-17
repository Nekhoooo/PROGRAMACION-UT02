"""Predice el orden de los mensajes (1)."""

for divisor in range(2, -1, -1):
    try:
        print("Dividiendo entre", divisor)
        resultado = 10 // divisor
    except ZeroDivisionError:
        print("No se puede dividir entre 0")
    else:
        print("Resultado:", resultado)
    finally:
        print("Fin del intento")
# Hará todas las divisiones hasta llegar a 0, donde dará error, pero seguirá en -1

"""Predice el orden de los mensajes (2)."""

for caracter in "4x0":
    try:
        numero = int(caracter)
        print("Inverso de", numero, "=", 1 / numero)
    except ValueError:
        print(caracter, "no es una cifra")
    except ZeroDivisionError:
        print("El 0 no tiene inverso")
print("Fin")

# 4 pondrá su inverso, = dará ValueError y 0 dará ZeroDivisionError

"""Predice el orden de los mensajes (3)."""

texto = "12"
try:
    print("Inicio")
    total = texto + 5
    print("Total:", total)
except ValueError:
    print("Valor no válido")
finally:
    print("Bloque finally")
print("Fin del programa")

# Dará error el programa, ya que el try no está preparado para un TypeError. Python es un lenguaje de tipado fuerte
# entonces no podrá sumar un str con un int.