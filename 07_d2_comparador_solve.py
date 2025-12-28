"""
EJERCICIO 7: ¿Mayor o Menor?
=============================

Vamos a comparar números.

TAREA:
------
1. Pregunta al usuario un número
2. Si el número es mayor que 50, muestra: "¡Es un número grande!"
3. Si el número es 50 o menor, muestra: "Es un número pequeño"

PISTA:
------
Usa if y else para tomar decisiones:

if condicion:
    # código si es verdadero
else:
    # código si es falso

Para comparar: > (mayor), < (menor), >= (mayor o igual), <= (menor o igual)
"""

# SOLUCIÓN:
numero: int = int(input("Dame un número: "))

if numero > 50:
    print("¡Es un número grande!")
else:
    print("Es un número pequeño")
