"""
EJERCICIO 6: ¿Cuántos años tendrás?
====================================

Vamos a calcular edades futuras.

TAREA:
------
1. Pregunta al usuario su edad actual
2. Calcula cuántos años tendrá dentro de 10 años
3. Muestra el resultado: "Dentro de 10 años tendrás [edad] años"

PISTA:
------
¡OJO! input() devuelve texto. Para hacer matemáticas necesitas convertirlo a número:
edad_str = input("¿Cuántos años tienes? ")
edad: int = int(edad_str)

Luego puedes hacer operaciones: edad_futura = edad + 10
"""

# SOLUCIÓN:
edad_str: str = input("¿Cuántos años tienes? ")
edad: int = int(edad_str)
edad_futura: int = edad + 10

print(f"Dentro de 10 años tendrás {edad_futura} años")