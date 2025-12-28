"""
EJERCICIO 15: Juego de Aventura Simple
=======================================

¡PROYECTO FINAL! Vamos a crear un mini juego de aventura.

TAREA:
------
Crea un juego donde:
1. El jugador ingresa su nombre
2. Tiene 3 puntos de vida inicialmente
3. Se enfrenta a 3 desafíos (puedes inventar los que quieras)
4. Para cada desafío, el jugador debe responder correctamente
5. Si acierta, gana 1 punto. Si falla, pierde 1 punto de vida
6. Al final, muestra el resultado del juego

EJEMPLO DE DESAFÍO:
-------------------
"¿Cuánto es 5 + 3?"
Si responde 8, gana un punto.
Si no, pierde una vida.

PISTA:
------
Usa variables para vida y puntos:
vida = 3
puntos = 0

Para cada pregunta:
- Usa input() para la respuesta
- Usa if para verificar
- Actualiza vida o puntos según corresponda

Puedes hacer preguntas de mates, de cultura general, etc.
¡Sé creativo!
"""

# SOLUCIÓN:
print(f"{'=' * 40}")
print("   ¡BIENVENIDO AL JUEGO DE AVENTURA!")
print(f"{'=' * 40}")

nombre = input("\n¿Cómo te llamas, aventurero? ")
print(f"\n¡Hola {nombre}! Tu aventura comienza ahora...\n")

vida = 3
puntos = 0

# DESAFÍO 1
print("DESAFÍO 1: Matemáticas")
print(f"Vidas: {vida} | Puntos: {puntos}")
respuesta1 = int(input("¿Cuánto es 7 + 8? "))
if respuesta1 == 15:
    puntos += 1
    print("¡Correcto! +1 punto\n")
else:
    vida -= 1
    print("¡Incorrecto! La respuesta era 15. -1 vida\n")

# DESAFÍO 2
if vida > 0:
    print("DESAFÍO 2: Adivinanza")
    print(f"Vidas: {vida} | Puntos: {puntos}")
    respuesta2 = input("¿Qué animal dice 'miau'? ").lower()
    if respuesta2 == "gato":
        puntos += 1
        print("¡Correcto! +1 punto\n")
    else:
        vida -= 1
        print(f"¡Incorrecto! La respuesta era 'gato'. -1 vida\n")

# DESAFÍO 3
if vida > 0:
    print("DESAFÍO 3: Multiplicación")
    print(f"Vidas: {vida} | Puntos: {puntos}")
    respuesta3 = int(input("¿Cuánto es 6 x 4? "))
    if respuesta3 == 24:
        puntos += 1
        print("¡Correcto! +1 punto\n")
    else:
        vida -= 1
        print("¡Incorrecto! La respuesta era 24. -1 vida\n")

# RESULTADO FINAL
print(f"{'=' * 40}")
print("        FIN DEL JUEGO")
print(f"{'=' * 40}")
print(f"Jugador: {nombre}")
print(f"Vidas restantes: {vida}")
print(f"Puntos totales: {puntos}")

if puntos >= 2:
    print("\n ¡VICTORIA! ¡Eres un gran aventurero!")
elif vida > 0:
    print("\n ¡Bien hecho! Completaste la aventura.")
else:
    print("\n ¡Oh no! Te has quedado sin vidas. ¡Inténtalo de nuevo!")
