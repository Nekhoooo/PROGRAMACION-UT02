"""UT02_A09. Menú de conversión de unidades."""


class ValorNegativoError(Exception):
    """Valor negativo donde se espera uno positivo."""


MILLAS_POR_KM = 0.621371
MENU = """
1. Kilómetros a millas
2. Millas a kilómetros
3. Grados Celsius a Fahrenheit
4. Grados Fahrenheit a Celsius
0. Salir"""

opcion = ""
while opcion != "0":
    print(MENU)
    opcion = input("Opción: ")
    match opcion:
        case "1":
            try:
                texto = int(input("Kilómetros: "))
                if texto > 0:
                    km = float(texto.replace(",", "."))
                    millas = km * MILLAS_POR_KM
                    resultado = f"{km:.2f} km = {millas:.2f} millas"
                    print(resultado.replace(".", ","))
                else:
                    raise ValorNegativoError("No se pueden introducir valores negativos")
            except ValueError:
                print("Solo se pueden introducir cifras")
                opcion = ""
        case "2":
            try:
                texto = int(input("Millas: "))
                if texto > 0:
                    millas = float(texto.replace(",", "."))
                    km = millas / MILLAS_POR_KM
                    resultado = f"{millas:.2f} millas = {km:.2f} km"
                    print(resultado.replace(".", ","))
                else:
                    raise ValorNegativoError("No se pueden introducir valores negativos")
            except ValueError:
                print("Solo se pueden introducir cifras")
                opcion = ""
        case "3":
            try:
                texto = int(input("Grados Fahrenheit: "))
            except ValueError:
                print("Solo se pueden introducir cifras")
                opcion = ""
            else:
                celsius = float(texto.replace(",", "."))
                fahrenheit = celsius * 9 / 5 + 32
                resultado = (f"{celsius:.2f} °C = "
                             f"{fahrenheit:.2f} °F")
                print(resultado.replace(".", ","))
        case "4":
            try:
                texto = int(input("Grados Celsius: "))
            except ValueError:
                print("Solo se pueden introducir cifras")
                opcion = ""
            else:
                fahrenheit = float(texto.replace(",", "."))
                celsius = (fahrenheit - 32) * 5 / 9
                resultado = (f"{fahrenheit:.2f} °F = "
                             f"{celsius:.2f} °C")
                print(resultado.replace(".", ","))
        case "0":
            print("Fin del programa")
        case _:
            print("Opción no válida")
