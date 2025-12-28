"""
EJERCICIO 8: Adivina el Número
===============================

Un mini juego de adivinanzas.

TAREA:
------
1. El programa tiene un número secreto (elige el que quieras, por ejemplo 7)
2. Pide al usuario que adivine el número
3. Si acierta, muestra: "¡Correcto! ¡Has ganado!"
4. Si no acierta, muestra: "¡Ups! No es ese número"

DESAFÍO EXTRA (opcional):
------------------------
Si el usuario falla, dile si su número es mayor o menor que el secreto.

PISTA:
------
import random
numero_secreto = random.randint(1, 10)
# Luego compara con ==
if numero_usuario == numero_secreto:
"""

# SOLUCIÓN BÁSICA:
import random  # Para generar números aleatorios
numero_secreto: int = random.randint(1, 10)  # Número aleatorio entre 1 y 10
numero_usuario: int = int(input("Adivina el número (entre 1 y 10): "))

if numero_usuario == numero_secreto:
    print("¡Correcto! ¡Has ganado!")
else:
    print("¡Ups! No es ese número")

# SOLUCIÓN CON DESAFÍO EXTRA:
"""
import random
numero_secreto = random.randint(1, 10)
numero_usuario = int(input("Adivina el número (entre 1 y 10): "))

if numero_usuario == numero_secreto:
    print("¡Correcto! ¡Has ganado!")
elif numero_usuario > numero_secreto:
    print("¡Ups! Tu número es demasiado grande")
else:
    print("¡Ups! Tu número es demasiado pequeño")
"""
