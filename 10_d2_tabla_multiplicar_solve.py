"""
EJERCICIO 10: Tabla de Multiplicar
===================================

Vamos a crear una tabla de multiplicar.

TAREA:
------
1. Pregunta al usuario qué tabla quiere ver (del 1 al 10)
2. Muestra la tabla completa de ese número

Ejemplo si el usuario elige 5:
5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
...
5 x 10 = 50

PISTA:
------
Usa un bucle for que vaya del 1 al 10.
Dentro del bucle, multiplica el número por i.
for i in range(1, 11):
    resultado = numero * i
    print(numero, "x", i, "=", resultado)
"""

# SOLUCIÓN:
numero: int = int(input("¿Qué tabla de multiplicar quieres ver? "))

print(f"\nTabla del {numero}:")
for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")