"""Cajero automático simplificado"""


class SaldoInsuficienteError(Exception):
    """No hay suficiente saldo para la transacción"""


class ImporteNoValidoError(ValueError):
    """El importe introducido no es válido"""


menu = "1. Ingresar; 2. Retirar; 3. Consultar saldo; 0. Salir\nOpción: "
saldo = 100 # saldo inicial de 100 €
salir = False # Condicional para salir del bucle, por defecto en falso

while not salir:
    opcion = input(menu)
    # Inicialmente puse la variable dentro del match, pero poniéndolo fuera nos ahorramos tener que poner en cada case la opcion nuevamente
    importe = 0 # Se reinicia el importe al por defecto que es 0 para que no se quede guardado el del usuario
    match opcion:
        case "1":
            try:
                importe = int(input("Importe: ")) # Siendo un cajero, no se pueden insertar decimales
                if importe <= 0: # No se puede hacer una transacción sin un valor mayor a 0
                    mensaje = f"El importe debe ser mayor a 0."
                    raise ImporteNoValidoError(mensaje)
            except ImporteNoValidoError as error:
                print(f"Importe no válido: {error}")
            except ValueError:
                print(f"Error: no se escribió el importe con cifras.")
            saldo += importe
            print("Transacción realizada.")
        case "2":
            try:
                importe = int(input("Importe: "))
                if saldo < importe: # No se podrá sacar más dinero del que hay en el saldo
                    mensaje = f"Tu saldo actual es de {saldo} €"
                    raise SaldoInsuficienteError(mensaje)
                saldo -= importe
                print("Transacción realizada.")
            except SaldoInsuficienteError as error:
                print(f"Saldo insuficiente: {error}")
            except ValueError:
                print(f"Error: no se escribió el importe con cifras.")
        case "3":
            saldo_europeo = f"{saldo:.2f}".replace(".", ",")
            print(f"Saldo actual: {saldo_europeo} €")
        case "0":
            salir = True # Cambiar la condicional para salir del bucle
        case _:
            print("Seleccione una opción válida")