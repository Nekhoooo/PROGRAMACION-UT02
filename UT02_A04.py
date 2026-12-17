"""Contador while y for con contador de silabas"""

#Parte A
num_1 = int(input("Inserta un numero: "))
num_2 = num_1 #Hacemos una "copia de seguridad" de num_1 ya que será modificado más tarde
suma = 0 #Valor para usar en los bucles y sumar todos los números resultantes

while num_1 > 0:
    suma += num_1
    num_1 -= 2
print(f"Suma de los pares (while): {suma}")

#Volvemos a valorizar suma ya que estaba modificada en el while anterior
suma = 0

for contador in range(num_2, 0, -2):
    suma += contador
print(f"Suma de los pares (for): {suma}")

#Parte B
VOCALES = "aeiouáéíóúüAEIOUÁÉÍÓÚÜ" #Texto con todas las vocales para luego comparar después


suma = 0
texto = input("Inserta un texto: ")


#La variable palabra cuenta cada caractér y lo transforma en un booleano
for palabra in texto:
    if palabra in VOCALES: #Si un caracter coincide con algo en VOCALES, dará True y por consecuente, sumara 1
        suma += 1
print(f"Vocales: {suma}")