"""
EJERCICIO 14: Lista de Tareas
==============================

Vamos a crear un programa que gestione una lista de tareas.

TAREA:
------
1. Crea una lista vacía llamada "tareas"
2. Usa un bucle while que se repita 3 veces
3. En cada repetición, pide al usuario una tarea y añádela a la lista
4. Al final, muestra todas las tareas que el usuario añadió

PISTA:
------
Para crear lista vacía: tareas = []
Para añadir elementos: tareas.append(elemento)

Puedes usar un contador:
contador = 0
while contador < 3:
    # tu código
    contador = contador + 1
"""

# SOLUCIÓN:
tareas = []
contador = 0

print("Vamos a crear una lista de tareas")
while contador < 3:
    tarea = input("Escribe una tarea: ")
    tareas.append(tarea)
    contador = contador + 1

print("\nTus tareas son:")
for tarea in tareas:
    print("- " + tarea)
