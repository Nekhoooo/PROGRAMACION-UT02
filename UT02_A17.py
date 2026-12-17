"""Casos de prueba del menú de conversión"""

# Primera revisión

"""
Caso | Entradas | Salida esperada | Salida obtenida | Correcto (Sí/No)
Salir del programa | opcion = 0 | Salir del programa | Salir del programa | Si
Caso 1 positivo | opcion = 1, texto = 2 | 2,00km = 1,24 millas | 2,00km = 1,24 millas | Si
Caso 1 negativo | opcion = 1, texto = -2 | Solo valores positivos | -2,00 km = -1,24 millas | No
Caso 1 no cifras | opcion = 1, texto = a | Seguir con el programa luego del error | ValueError | No
Caso 2 decimal | opcion = 2, texto = 2.5 | 2,50 millas = 4,02 km | 2,50 millas = 4,02 km | Si
Caso 2 coma decimal | opcion = 2, texto = 2,5 | 2,50 millas = 4,02 km | 2,50 millas = 4,02 km | Si
Caso 3 postivo y decimal | opcion = 3, texto = 40.00 | 40,00 °C = 104,00 °F | 40,00 °C = 104,00 °F | Si
Caso 3 negativo | opcion = 3, texto = -40 | -40,00 ºC = -40,00 ºF | -40,00 ºC = -40,00 ºF | Si
Caso 3 coma decimal y valor conocido | opcion = 3, texto = 40,00 | 40,00 ºC = 104,00 ºF | 40,00 ºC = 104,00 ºF | Si
Caso 3 valor conocido | opcion = 3, texto = 100 | 100,00 ºC = 212,00 ºF | 100,00 °C = 212,00 °F | Si
Caso 3 no cifras | opcion = 3 texto = a | Seguir con el programa luego del error | ValueError | No
Escribir opción no definida | opcion = 5 | Opción no válida | Opción no válida | Si
"""

# Segunda revisión

