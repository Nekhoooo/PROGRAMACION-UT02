"""Lectura validada de notas (0-10)"""

def leer_nota():
    """Pide una nota hasta que es válida y la devuelve."""
    valido = False
    while not valido:
        texto = input("Nota (0-10): ")
        try:
            nota = float(texto.replace(",", "."))
            if nota < 0 or nota > 10:
                print("La nota debe estar entre 0 y 10")
            else:
                valido = True
        except ValueError:
            print(f"{texto} no válido")
    return nota



nota1 = leer_nota()
nota2 = leer_nota()
nota3 = leer_nota()
media = (nota1 + nota2 + nota3) / 3

print(f"{media:.2f} es la media")