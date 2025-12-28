"""
EJERCICIO 5: Interacción con el Usuario
========================================

Ahora vamos a hacer que el programa hable con nosotros.

TAREA:
------
1. Pregunta al usuario su nombre y guárdalo en una variable
2. Pregunta al usuario su color favorito y guárdalo en una variable
3. Muestra un mensaje personalizado:
   "¡Hola [nombre]! Me gusta que tu color favorito sea [color]"

PISTA:
------
Para pedir información al usuario usa: input("¿Tu pregunta?")
Ejemplo: nombre = input("¿Cómo te llamas? ")
"""

# SOLUCIÓN:
nombre: str = input("¿Cómo te llamas? ")
color: str = input("¿Cuál es tu color favorito? ")

print(f"¡Hola {nombre}, me gusta que tu color favorito sea {color}!")
