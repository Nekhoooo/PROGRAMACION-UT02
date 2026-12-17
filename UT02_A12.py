"""División segura"""

try:
    dividendo = float(input("Dividendo: ").replace(",", "."))
    divisor = float(input("Divisor: ").replace(",", "."))
    dividendo / divisor # Probar si se puede dividir para comprobar que divisor no sea 0
except ValueError as error:
    print("Solo se leen números escritos como cifras")
except ZeroDivisionError as cero:
    print("No se puede dividir por 0")
else: # Solo se hará si no hay ningún error
    print(f"{dividendo / divisor}".replace(".", ","))
finally:
    print("Operación terminada")