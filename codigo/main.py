# Proyecto: Piedra, Papel o Tijera

import random

# Funcion principal del programa
def main():

    # Contadores de resultados
    victorias = 0
    derrotas = 0
    empates = 0

    # Opciones del juego
    opciones = ["piedra", "papel", "tijera"]

    # Ciclo para repetir las partidas
    while True:

        print("\n ")
        print("    PIEDRA, PAPEL O TIJERA")
        print(" ")

        print("1. Piedra")
        print("2. Papel")
        print("3. Tijera")

        # Pedir la opcion al jugador
        eleccion = input("\nSelecciona una opcion (1-3): ")

        # Validar la opcion ingresada
        if eleccion not in ["1", "2", "3"]:
            print("Opcion no valida. Intenta nuevamente.")
            continue

        # Convertir el numero en una opcion
        jugador = opciones[int(eleccion) - 1]

        # La computadora elige aleatoriamente
        computadora = random.choice(opciones)

        print("\nTu eleccion:", jugador)
        print("Eleccion de la computadora:", computadora)

        # Comprobar quien gana
        if jugador == computadora:
            print("Resultado: ¡Empate!")
            empates += 1

        elif (jugador == "piedra" and computadora == "tijera") or \
             (jugador == "papel" and computadora == "piedra") or \
             (jugador == "tijera" and computadora == "papel"):
            print("Resultado: ¡Ganaste!")
            victorias += 1

        else:
            print("Resultado: Perdiste.")
            derrotas += 1

        # Mostrar el marcador actualizado
        print("\n----- MARCADOR -----")
        print("Victorias:", victorias)
        print("Derrotas:", derrotas)
        print("Empates:", empates)

        # Preguntar si desea jugar otra vez
        continuar = input("\n¿Deseas jugar otra vez? (si/no): ").lower()

        if continuar != "si":
            break

    # Mostrar resultados finales
    print("\n ")
    print(" RESULTADOS FINALES")
    print(" ")
    print("Victorias:", victorias)
    print("Derrotas:", derrotas)
    print("Empates:", empates)
    print("\nGracias por jugar. ¡Hasta pronto!")


# Ejecutar el programa
if __name__ == "__main__":
    main()
