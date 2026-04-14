
# aquí van las funciones auxiliares

def menu_jugador():
    print("\n​◻️◻️​​   MENÚ DEL JUEGO ◻️◻️")
    print("1. Disparar 🔫")
    print("2. Ver mi tablero con mis barcos y los impactos del enemigo 🚢​💥​")
    print("3. Ver tablero de la máquina con mis disparos 🤖​🔫​")
    print("4. Salir del juego ❌​")
    opcion = input("Elige una opción (1/2/3/4): ").strip()
        
    while opcion not in ("1", "2", "3", "4"):
        print("⚠️​ Entrada no válida. Debes elegir un número del 1 al 4 ⚠️​")
        opcion = input("Elige una opción (1/2/3/4): ").strip()   
    return opcion


def menu_inicio():
    print("\n====◻️​◻️  ¿TE APETECE JUGAR? ◻️​◻️=====")
    print("1. Empezar partida 🎮")
    print("2. Salir ❌")
    print("==================================")

    while True:
        opcion = input("Elige una opción (1/2): ").strip()
        if opcion in ("1", "2"):
            return opcion
        else:
            print("⚠️ Opción no válida. Intenta de nuevo. ⚠️")