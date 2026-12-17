"""Menú de conversión de unidades"""

MILLAS = 0.621371
KILOMETROS = 1.609344
MENU = "\n1. Kilómetros a millas\n2. Millas a kilómetros\n3. ºC a ºF\n4. ºF a ºC\n0. Salir\nOpción: "


# Todos los valores serán igual a 0 por defecto
grados_c = 0
grados_f = 0
kilometros = 0
millas = 0
suma = 0 # Variable que se encargara de mostrar el valor introducido antes de modificarlo
opcion = input(MENU)

while opcion != "0":
    match opcion:
        case "1":
            kilometros = float(input("Ingresa los kilometros: ").replace(",", "."))
            suma += kilometros
            kilometros *= MILLAS
            print(f"{suma:.2f} km son {kilometros:.2f} millas".replace(".", ","))
        case "2":
            millas = float(input("Ingresa los millas: ").replace(",", "."))
            suma += millas
            millas *= KILOMETROS
            print(f"{suma:.2f} millas son {millas:.2f} km")
        case "3":
            grados_c = float(input("Ingresa los ºC: ").replace(",", "."))
            suma += grados_c
            grados_c = (grados_c * 1.8) + 32
            print(f"{suma:.2f} ºC son {grados_c:.2f} ºF")
        case "4":
            grados_f = float(input("Ingresa los ºF: ").replace(",", "."))
            suma += grados_f
            grados_f = (grados_f - 32) / 1.8
            print(f"{suma:.2f} ºF son {grados_f:.2f} ºC")
        case _:
            print("No se ha seleccionado una opción valida, pruebe otra vez.")
    suma = 0 # Revalorizar suma a 0 para poder volverla a utilizar en otros casos
    opcion = input(MENU)
print("Se ha salido del programa, ¡adiós!")