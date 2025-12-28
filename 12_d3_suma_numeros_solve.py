"""
EJERCICIO 12: Suma de Números
==============================

Vamos a crear una función que sume números.

TAREA:
------
1. Crea una función llamada "sumar" que reciba dos números
2. La función debe devolver la suma de esos números
3. Prueba la función sumando 25 + 17 y muestra el resultado

PISTA:
------
Para crear una función:
def nombre_funcion(parametro1, parametro2):
    resultado = parametro1 + parametro2
    return resultado

Para usar la función:
resultado = nombre_funcion(5, 3)
"""

# SOLUCIÓN:
def sumar(numero1: int, numero2: int) -> int:
    resultado = numero1 + numero2
    return resultado

# Probamos la función
resultado: int = sumar(25, 17)
print(f"25 + 17 = {resultado}")
