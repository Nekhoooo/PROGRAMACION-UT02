"""Precio de una entrada de cine"""

PRECIO = 9 #euros
SUPLEMENTO = 1 #euros
DESCUENTO = 0.25

edad = int(input("Ingresa su edad: "))
if edad < 0: #El programa no se ejecutará al no tener una edad válida
    print("Edad no válida")
else:
    if not 12 < edad < 64:
        PRECIO -= 3 #euros
    print("1.Lunes\n2.Martes\n3.Miércoles\n4.Jueves\n5.Viernes\n6.Sábado\n7.Domingo")
    opcion = int(input("Ingresa su opción: "))

    match opcion:
        case 1 | 2 | 4 | 5:
            print(f"Precio de la entrada: {PRECIO:.2f} €".replace(".", ","))
        case 3:
            print(f"Precio de la entrada: {PRECIO * (1 - DESCUENTO):.2f} €".replace(".", ","))
        case 6 | 7:
            print(f"Precio de la entrada: {PRECIO + SUPLEMENTO:.2f} €".replace(".", ","))
        case _:
            print(f"Opción no válida")