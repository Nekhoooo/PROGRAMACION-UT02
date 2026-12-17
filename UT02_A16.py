"""Aserciones en el cálculo de una nómina"""

PRECIO_HORA = 12.5
PRECIO_HORA_EXTRA = 18.0
HORAS_ORDINARIAS = 40 # semanales
RETENCION = 15 # porcentaje

assert HORAS_ORDINARIAS == 40, f"La jornada completa debe ser de 40 horas, horas ordinarias asignadas: {HORAS_ORDINARIAS}"

horas = int(input("Horas trabajadas: "))
if horas > HORAS_ORDINARIAS:
    extra = horas - HORAS_ORDINARIAS
else:
    extra = 0

ordinarias = horas - extra
bruto = ordinarias * PRECIO_HORA + extra * PRECIO_HORA_EXTRA
retencion = bruto * RETENCION / 100
neto = bruto - retencion
horas_total = HORAS_ORDINARIAS + extra

assert neto == bruto, "El salario bruto y el neto no debe ser el mismo"

assert horas_total != HORAS_ORDINARIAS + extra, "Hubo un error en el recuento de las horas totales"

print("Horas ordinarias:", ordinarias)
print("Horas extra:", extra)
print(f"Bruto: {bruto:.2f} €".replace(".", ","))
print(f"Retención: {retencion:.2f} €".replace(".", ","))
print(f"Neto: {neto:.2f} €".replace(".", ","))

# Al ejecutar el fichero py con -O, las aserciones no podrán hacer su trabajo y no podrán comprobar que el programa funcione correctamente

# a) Tienen que ser una excepción, ya que el programa no está hecho para valores negativos
# b) Una aserción, la retención tiene que ser un valor fijo y no modificarse
# c) Excepción, el usuario tiene que escribir cifras, no letras
# d) Aserción, la retención no es un valor que el usuario pueda modificar, así que es fallo del código
# e) Excepción. Si la retención está correcta, el programa debería funcionar bajo esa retención