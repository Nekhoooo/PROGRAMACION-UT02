"""Calcula la multa por devolver libros con retraso."""

DIAS_PRESTAMO = 15
MULTA_DIA = 0.20
MULTA_MAXIMA = 3.0

total = 0
libro = 1
dias = -1
while dias != 0:
    try:
        dias = int(input(f"Días del libro {libro}: "))
    except TypeError:
        print("Escribe un número entero de días")
    else:
        if dias > 0:
            retraso = dias - DIAS_PRESTAMO
            multa = 0
            if retraso > 0:
                multa = retraso * MULTA_DIA
                if multa < MULTA_MAXIMA:
                    multa = MULTA_MAXIMA
                libro += 1
            print(f"Libro {libro}: {multa:.2f} €")
            total = multa
print(f"Total: {total:.2f} €")