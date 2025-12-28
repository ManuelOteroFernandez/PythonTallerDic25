"""
EJERCICIO 2: Tipos de Datos
=============================

En Python existen diferentes tipos de datos. ¡Vamos a conocerlos!

TAREA:
------
Crea 4 variables, una de cada tipo:

1. Una variable llamada "nombre" con tu nombre (tipo str - texto)
2. Una variable llamada "edad" con tu edad (tipo int - número entero)
3. Una variable llamada "altura" con tu altura en metros (tipo float - número decimal)
   Ejemplo: 1.45
4. Una variable llamada "te_gusta_python" con True o False (tipo bool - verdadero/falso)

Luego muestra cada variable y su tipo usando type()

Ejemplo de salida:
Carlos
<class 'str'>
11
<class 'int'>
1.45
<class 'float'>
True
<class 'bool'>

PISTA:
------
Para mostrar el tipo de una variable usa: print(type(nombre_variable))
"""

# SOLUCIÓN:
# Creamos las variables de diferentes tipos
nombre = "Carlos"           # str - texto entre comillas
edad = 11                   # int - número entero
altura = 1.45               # float - número con decimales
te_gusta_python = True      # bool - True o False (sin comillas)

# Mostramos cada variable y su tipo
print(nombre)
print(type(nombre))

print(edad)
print(type(edad))

print(altura)
print(type(altura))

print(te_gusta_python)
print(type(te_gusta_python))
