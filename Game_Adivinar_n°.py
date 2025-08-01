# Game_Adivinar_número.py
# Este es un juego simple de adivinar un número entre 1 y 1000
# donde el jugador tiene que adivinar el número secreto generado aleatoriamente.
# El jugador recibe pistas sobre si su número es mayor o menor que el número secreto,
# y también recibe pistas de temperatura para ayudarle a acercarse al número correcto.
import random
nombrejugador = input("Ingrese su nombre: ")
print(f"Hola {nombrejugador}, ¡bienvenido al juego de adivinar el número!")

def adivinar_numero():
    numero_secreto = random.randint(1, 1000)
    intentos = 0
    print("He elegido un número entre 1 y 1000. Intenta adivinarlo.")

    while True:
        try:
            adivinado = int(input("Introduce tu número: "))
            intentos += 1

            if adivinado < 1 or adivinado > 1000:
                print("Por favor, introduce un número entre 1 y 1000.")
                continue

            if adivinado == numero_secreto:
                print(f"¡Felicidades! Has adivinado el número {numero_secreto} en {intentos} intentos.")
                break

            # Determinar si el número secreto es mayor o menor
            mayor_o_menor = "mayor" if adivinado < numero_secreto else "menor"
            diferencia = abs(numero_secreto - adivinado)

            # Proporcionar pistas de temperatura con orientación
            if diferencia >= 400:
                print(f"¡Frío! Estás muy lejos, el número es {mayor_o_menor}.")
            elif diferencia >= 100:
                print(f"¡Tibio! Estás cerca, el número es {mayor_o_menor}.")
            else:
                print(f"¡Caliente! Estás muy cerca, el número es {mayor_o_menor}.")

        except ValueError:
            print("Por favor, introduce un número válido.")
            continue

# Iniciar el juego
adivinar_numero()

# Preguntar al jugador si quiere volver a jugar
print(f'{nombrejugador}, ¿quieres volver a jugar a adivinar el número? (si/no)')
respuesta = input().strip().lower()
if respuesta == 'si':
    adivinar_numero()
else:
    print(f'Gracias, {nombrejugador} por jugar. ¡Hasta la próxima!')