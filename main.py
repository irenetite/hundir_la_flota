from clases import Tablero, Jugador
from variables import barcos
from funciones import menu_jugador, menu_inicio
import os
import time

os.system("cls")   # limpio la consola antes de bienvenida

# bienvenida al jugador
print("=========================================")
print("      BIENVENIDO A HUNDIR LA FLOTA     ")
print("=========================================\n")
print("Instrucciones:")
print("▫ Introduce coordenadas para disparar (ej: A5, C9, J0)💥")
print("▫ Si aciertas, vuelves a disparar✔️")
print("▫ Si fallas, dispara la máquina​​✖️​")
print("▫ Gana quien hunda todos los barcos del rival👍​👎")

opcion = menu_inicio()
if opcion == "2":
    print("❌ Saliendo del juego... ❌")
    exit()

# inicializo los tableros
tablero_jugador = Tablero("jugador", barcos)
tablero_maquina = Tablero("maquina", barcos)


# creo los jugadores
jugador_jugador = Jugador("Jugador", "jugador")
jugador_maquina = Jugador("Máquina", "maquina")

# empezamos:
turno = "jugador"

victoria = False


while True: # bucle turno jugador
    print("\n------------------------------------------")
    print(f"          ⚔️  ​TURNO DEL {turno.upper()} ⚔️​          ")
    print("------------------------------------------\n")


    if turno == "jugador": # muestro los tableros del jugador al empezar su turno
        print("\n===============​🟪 TU TABLERO​ 🟪==============\n")
        tablero_jugador.mostrar(modo="real")
        print()
        print("\n==========🟧 ​TABLERO DEL ENEMIGO 🟧​=========\n")
        tablero_jugador.mostrar(modo="disparos")
        print()

        while True: #
            '''mantiene abierto el menú interno del turno del jugador.puedo disparar, ver su tablero,
            ver el tablero enemigo, salir. el turno no avanza hasta que el jugador haga una acción válida'''
            opcion = menu_jugador()
            if opcion == "1":
                print("\n===============​🟪 TU TABLERO ​🟪==============\n")
                tablero_jugador.mostrar(modo="real")
                print()
                print("\n==========🟧 ​TABLERO DEL ENEMIGO 🟧​=========\n")
                tablero_jugador.mostrar(modo="disparos")
                print()
                fila, columna = jugador_jugador.coordenadas(tablero_jugador.tablero_disparos) # pido coordenadas y las convierto
                print(f"​🔫​Disparas a {chr(fila + 65)}{columna + 1}​🔫​")
                mensaje = tablero_jugador.disparar(tablero_maquina, jugador_jugador, fila, columna) # llamo a disparar y compruebo el disparo
                # actualizo tableros y muestro:
                print("\n===============​🟪 TU TABLERO​ 🟪==============")
                tablero_jugador.mostrar(modo="real")
                print()
                print("\n==========🟧 ​TABLERO DEL ENEMIGO 🟧​=========")
                tablero_jugador.mostrar(modo="disparos")
                print()
                print(mensaje)
                
                '''
                # 👇 ESTO PARA HACER PRUEBAS, VEO EL TABLERO ENEMIGO CON SUS BARCOS PARA TERMINAR ANTES DE JUGAR
                print("\n===== DEBUG: TABLERO REAL DE LA MÁQUINA =====")
                tablero_maquina.mostrar("real")
                print("=============================================\n")
                # 👆 LUEGO QUITO ESTO
                '''
                
                if tablero_maquina.todos_hundidos(): # todos barcos hundidos? si? no?
                    print("\n🎉💃 ¡¡GANASTE!! 💃🎉 Todos los barcos enemigos están hundidos 👏 👏 ")
                    victoria = True
                    break # rompe menu jugador
                
                if mensaje.startswith("💧"): # si fue agua, pasa turno
                    turno = "maquina"
                    break
                if mensaje.startswith("⚠️"): # si fue casilla repetida, no cambio turno, repeto dentro del menú
                    continue
                continue
               
            elif opcion == "2":
                print("\nTu tablero:")
                tablero_jugador.mostrar(modo="real")
            elif opcion == "3":
                print("\nTablero de la máquina con tus disparos:")
                tablero_jugador.mostrar(modo="disparos")
            elif opcion == "4":
                print("❌ ​Saliendo del juego... ❌​")
                exit()
            else:
                print("⚠️ Opción no válida ⚠️")
        if victoria:
            break # salgo del turno si gané


    else: # turno de la máquina
        print("La máquina está disparando...\n")
        mensaje = tablero_maquina.disparar(tablero_jugador, jugador_maquina)
        print(mensaje)
        if mensaje.startswith("💧"):
            turno = "jugador"
        tablero_jugador.mostrar("real")
        if tablero_jugador.todos_hundidos():
            print("\n💀💀 LA MÁQUINA GANÓ 💀💀 Todos tus barcos están hundidos 😈​😈​")
            break

    # fin de la jugada completa:
    time.sleep(4)  # opcional, para que dé tiempo a leer
    os.system("cls")       # limpia la consola en Windows


