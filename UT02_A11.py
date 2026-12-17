"""Piedra, papel o tijera"""

import random

MENU = "\n1.Piedra\n2.Papel\n3.Tijera\nElige tu jugada: "
MINIMO = 1
MAXIMO = 3


eleccion_usu = int(input(MENU)) # Elección del usuario
eleccion_maq = random.randint(1, 3) # Elección de la máquina
marcador = 1 # Puntuación del usuario


while marcador >= MINIMO and marcador < MAXIMO:
    # Renombrar la elección de la máquina para mostrarle al usuario
    if eleccion_maq == 1:
        eleccion_maq = "piedra"
    elif eleccion_maq == 2:
        eleccion_maq = "papel"
    else:
        eleccion_maq = "tijera"
    match eleccion_usu:
        # Empate no sumará ni restará a la puntuación
        case 1:
            if eleccion_maq == "piedra":
                print("Empate")
                print(f"Puntuación: {marcador}")
            elif eleccion_maq == "papel":
                print(f"Perdiste, máquina eligió {eleccion_maq}")
                marcador -= 1
                print(f"Puntuación: {marcador}")
            else: # Tijera
                print(f"Ganaste, máquina eligió {eleccion_maq}")
                marcador += 1
                print(f"Puntuación: {marcador}")
        case 2:
            if eleccion_maq == "piedra":
                print(f"Ganaste, máquina eligió {eleccion_maq}")
                marcador += 1
                print(f"Puntuación: {marcador}")
            elif eleccion_maq == "papel":
                print("Empate")
                print(f"Puntuación: {marcador}")
            else: # Tijera
                print(f"Perdiste, máquina eligió {eleccion_maq}")
                marcador -= 1
                print(f"Puntuación: {marcador}")
        case 3:
            if eleccion_maq == "piedra":
                print(f"Perdiste, máquina eligió {eleccion_maq}")
                marcador -= 1
                print(f"Puntuación: {marcador}")
            elif eleccion_maq == "papel":
                print(f"Ganaste, máquina eligió {eleccion_maq}")
                marcador += 1
                print(f"Puntuación: {marcador}")
            else: # Tijera
                print("Empate")
                print(f"Puntuación: {marcador}")
        case _:
            print("Elección inválida")
            eleccion_usu = int(input(f"Elige nuevamente\n{MENU}"))
    eleccion_usu = int(input(f"Elige nuevamente\n{MENU}"))
    eleccion_maq = random.randint(1, 3)
if eleccion_maq == 1:
    eleccion_maq = "Piedra"
elif eleccion_maq == 2:
    eleccion_maq = "Papel"
else:
    eleccion_maq = "Tijera"
if marcador == 0:
    print(f"Ganó la máquina, tú puntuación llegó a {marcador}. Última elección de la máquina: {eleccion_maq}")
else:
    print(f"Ganaste, superaste los {marcador} puntos. Última elección de la máquina: {eleccion_maq}")