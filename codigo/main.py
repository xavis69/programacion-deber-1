# Proyecto: Piedra, Papel o Tijera

# Importamos random para generar la eleccion de la computadora
import random

# Funcion principal del programa
def main():

    print("==============================")
    print("    PIEDRA, PAPEL O TIJERA")
    print("==============================")

    # Mostramos las opciones disponibles
    print("1. Piedra")
    print("2. Papel")
    print("3. Tijera")

    # Solicitamos la eleccion del jugador
    jugador = input("\nSelecciona una opcion: ").lower()

    # Opciones de la computadora
    opciones = ["piedra", "papel", "tijera"]

    # La computadora selecciona una opcion aleatoria
    computadora = random.choice(opciones)

    # Mostramos las elecciones
    print("\nTu eleccion:", jugador)
    print("Eleccion de la computadora:", computadora)

    # Comparamos las elecciones para determinar el resultado
    if jugador == computadora:
        print("\nResultado: ¡Empate!")

    elif jugador == "piedra" and computadora == "tijera":
        print("\nResultado: ¡Ganaste!")

    elif jugador == "papel" and computadora == "piedra":
        print("\nResultado: ¡Ganaste!")

    elif jugador == "tijera" and computadora == "papel":
        print("\nResultado: ¡Ganaste!")

    elif jugador in opciones:
        print("\nResultado: Perdiste.")

    else:
        print("\nOpcion no valida. Intenta nuevamente.")


# Ejecutamos el programa
if __name__ == "__main__":
    main()
