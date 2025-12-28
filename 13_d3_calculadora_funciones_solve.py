"""
EJERCICIO 13: Calculadora Personal
===================================

Crea una función que haga varias operaciones matemáticas.

TAREA:
------
1. Crea una función llamada "calculadora" que reciba 3 parámetros:
   - numero1
   - numero2
   - operacion (puede ser "suma", "resta", "multiplicacion" o "division")
2. La función debe hacer la operación indicada y devolver el resultado
3. Prueba tu función con diferentes operaciones

PISTA:
------
Usa if/elif para decidir qué operación hacer:
if operacion == "suma":
    return numero1 + numero2
elif operacion == "resta":
    return numero1 - numero2
...
"""

# SOLUCIÓN:
def calculadora(numero1: int, numero2: int, operacion: str) -> float:
    if operacion == "suma":
        return numero1 + numero2
    elif operacion == "resta":
        return numero1 - numero2
    elif operacion == "multiplicacion":
        return numero1 * numero2
    elif operacion == "division":
        return numero1 / numero2
    else:
        return None # Operación no válida

# Probamos la función
print("10 + 5 =", calculadora(10, 5, "suma"))
print("10 - 5 =", calculadora(10, 5, "resta"))
print("10 * 5 =", calculadora(10, 5, "multiplicacion"))
print("10 / 5 =", calculadora(10, 5, "division"))
