"""Mayor de tres números y paridad"""

num_1 = int(input("Primer número: "))
num_2 = int(input("Segundo número: "))
num_3 = int(input("Tercer número: "))

#Comparador de mayores y menores
if num_1 > num_2 and num_1 > num_3:
    mayor = num_1
elif num_2 > num_1 and num_2 > num_3:
    mayor = num_2
else:
    mayor = num_3

par_o_impar = "par" if mayor % 2 == 0 else "impar"
mul_5 = "es" if mayor % 5 == 0 else "no es" #¿Es múltiplo de 5?

print(f"El número más grande es {mayor}")
print(f"{mayor} es {par_o_impar}")
print(f"{mayor} {mul_5} múltiplo de 5")

