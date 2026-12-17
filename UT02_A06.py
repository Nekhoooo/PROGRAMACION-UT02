"""Adivina el número"""
import random

MAX_INTENTOS = 7

num = random.randint(1, 100)
num_intentos = 1
num_usuario = 0

print("He pensado un número del 1 al 100.")

while num_usuario != num or num_intentos > MAX_INTENTOS:
    num_usuario = int(input(f"Intento {num_intentos}: "))
    if num_usuario < num:
        print("Es mayor.")
        #Solo se suma uno cuando no se acierta el número, si no se sumaria uno incluso acertando
        num_intentos += 1
    elif num_usuario > num:
        print("Es menor.")
        num_intentos += 1

#Dependiendo si acertó o no, se muestra un print u otro
if num_usuario == num:
    print(f"¡Has acertado el número {num} en el {num_intentos}º intento!")
else:
    print(f"Has fallado :(, el número era {num}.")