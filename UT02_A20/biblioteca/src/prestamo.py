"""Gestión de préstamos en un lector"""


class CarneError(Exception):
    "Número de carné no válido"


PRESTAMO = 15 # días
MAX_LIBROS = 3
RETRASO = 0.20 # euros
MULTA_MAX = 3 # euros
MAX_CARAC_CARNE = 6 # Constante en los caracteres máximos del carné por si cambia en algún momento

assert MULTA_MAX <= 3, "La multa máxima no puede ser superior a 3 euros"
assert 0 < MAX_LIBROS <= 3, "El máximo de libros tiene que ser superior a 0 y menor a 3"

intentos = 3 # Intentos que tiene el usuario para poder introducir el carné antes de que se cierre el programa
valor = False

while not valor and intentos > 0:
    carne = input("Carné de lector: ")
    try:
        carne_num = int(carne)
        if len(carne) < MAX_CARAC_CARNE:
            raise CarneError("El carné tiene seis cifras")
        total = 0  # Variable para sumar los números sin incluir el último
        comprobante = 0  # Variable para comprobar el control con el último dígito
        suma = carne_num  # Se guarda el carné para poder operar con él
        control = carne_num % 10  # Sacar el control para poder comprobar el carné

        for numeros in range(MAX_CARAC_CARNE): # No hace falta un + 1, ya que solo nos interesa hasta el penúltimo número
            suma //= 10 # Se hace decimal
            total += suma % 10 # Se opera el decimal anterior para ir sumándolos
            if numeros == 0:  # Se guarda el último número para que sea igual al control
                comprobante = total # En este caso, total es el penúltimo número del carné
        if control != comprobante:
            raise CarneError("Dígito de control erróneo")
    except ValueError:
        print("El carné solo tiene cifras")
        intentos -= 1
    except CarneError as error:
        print(error)
        intentos -= 1
    else: # Solo saldrá del bucle de intentos hasta que se introduzca un carné válido
        valor = True


validacion = True # Condicional para el bucle opcion

if intentos == 0:
    print("Carné bloqueado: acude al mostrador")
    validacion = False # Condicional para que no entre en el bucle por haber fallado todos los intentos

menu = "1. Prestar  2. Devolver  3. Resumen  4. Salir\nOpción: "
prestados = 0 # Libros prestados, por defecto 0
devueltos = 0 # Libros devueltos, por defecto 0
copia = prestados # Solo es una copia para los libros prestados. Necesario para más adelante
opcion = "" # Condicional para el bucle opcion
multa_total = 0

while opcion != 4 and validacion:
    multa = 0
    try:
        opcion = int(input(menu))
    except ValueError:
        print("Elige una opción")
    else:
        match opcion:
            case 1: # Prestar
                if prestados < MAX_LIBROS:
                    copia = prestados # Guardar en una copia los prestados para el caso 3
                    prestados = int(input("Libros: "))
                    if prestados > MAX_LIBROS:
                        print("Puedes llevarte de 1 a 3")
                        prestados = copia
                    else:
                        if prestados == 1:
                            print(f"Préstamo de {prestados} libro")
                        else:
                            print(f"Préstamo de {prestados} libros")
                else:
                    print(f"Ya tienes {MAX_LIBROS} libros")
            case 2: # Devolver
                if prestados <= 0:
                    print("No tienes libros que devolver")
                else:
                    dias = int(input("Días de préstamo: "))
                    prestados -= 1
                    devueltos += 1
                    if dias > PRESTAMO:
                        for multiplicacion in range(PRESTAMO + 1, dias + 1):
                            multa += RETRASO
                        if multa > MULTA_MAX: # Si la multa supera la multa máxima por libro, se muestra solo el máximo
                            print(f"Multa: {MULTA_MAX:.2f} €")
                            multa_total += MULTA_MAX
                        else:
                            print(f"Multa: {multa:.2f} €")
                            multa_total += multa
            case 3: # Información
                print(f"Prestados: {prestados} | Devueltos: {devueltos}\nMultas: {multa_total:.2f} €")
            case 4: # Salir
                validacion = False # Condicional para salir del bucle
                # Si quedan libros por devolver, se le recordará al usuario
                if prestados == 0:
                    print("Hasta pronto")
                else:
                    print(f"Hasta pronto. Sin devolver: {prestados}")
            case 0: # :)
                print(f"Esto porque me da rabia que no se utilice la suma del carne para nada: {total}")
            case _:
                print("Opción no válida")