import numpy as np
import random
from variables import filas_por_letras

class Jugador:
    '''creo una clase Jugador para diferenciar al jugador y al ordenador
    guardo su nombre, tipo y gestiono cómo obtiene coordenadas'''
    def __init__(self, nombre, tipo):
        self.nombre = nombre # nombre del jugador u ordenador
        self.tipo = tipo # jugador o máquina
    def coordenadas(self, tablero_disparos=None):
        '''devuelvo una coordenada. si jugador: pide input y valida formato,
        si máquina: coordenadas aleatorias evitando repetir disparos.
        añado el parámetro 'tablero_disparos' para que la máquina pueda consultar
        el tablero donde guarda sus disparos anteriores. el jugador no lo usa,
        pero la máquina sí lo necesita para evitar repetir coordenadas'''
        if self.tipo == "jugador": # si es el jugador, pido coordenadas manualmente
            while True:  # como el jugador puede meter coordenadas erróneas, voy a hace run while que se repite hasta que el jugador meta coordenadas válidas
                coord = input("Introduce las coordenadas de tu disparo (ej: B4, F10): ").upper().strip() # lo pido así porque en el juego, de toda la vida, se han dado las coordenadas por letra y número
                if len(coord) < 2: # longitud mínima, al menos 2 caracteres de letra + número
                    print("No es válido, usa formato como B4 o F10.")
                    continue
                letra = coord[0] # como str es un iterable, digo que el primer índice corresponde a la letra de la fila
                numero = coord[1:] # el resto, que es un número, son las columnas
                if letra not in filas_por_letras: # compruebo que la letra está dentro de mi diccionario
                    print("La fila debe ser una letra entre la A y la J.")
                    continue
                if not numero.isdigit(): # compruebo que es un número entero
                    print("La columna debe ser un número.")
                    continue
                column_num = int(numero)
                if not (1 <= column_num <= 10): # compruebo que es un número del 1 al 10
                    print("La columna debe estar entre el 1 y el 10.")
                    continue
                fila = filas_por_letras[letra] # Si todo es válido, convierto letra a índice para que lo entienda python
                columna = int(numero) - 1 # resto 1 porque quiero que el jugador no se líe, ya que para él lo natural es que las columnas no empiecen por 0, sino por 1
                return fila, columna # devuelvo las coordenadas en índices de python           
        else: # si es la máquina, elige coordenadas aleatorias
            intentos = 0
            while True: # la máquina elegirá coordenadas aleatorias, pero comprobando antes que no haya disparado ya en esa casilla
                fila = random.randint(0, 9) # desde la fila 0 hasta la fila 9
                columna = random.randint(0, 9) # desde la columna 0 hasta la 9
                if tablero_disparos[fila, columna] == " ": # para que la máquina no repita miramos si en el tablero de disparos de la máquina, esa casilla está vacía (" "). si está vacía, significa que la máquina nunca disparó ahí
                    print(f"El ordenador dispara a {chr(fila + 65)}{columna + 1}") # ahora sumamos 1 porque el ordenador la elegirá con las coordenadas de python
                    return fila, columna # devuelvo las coordenadas en índices de python 
                intentos += 1 # si el tablero está casi lleno y no encuentra casillas libres al azar, no se quedará atrapada. el juego seguirá funcionando fluido hasta el final
                if intentos > 200: # tablero casi lleno
                    for i in range(10): # busco la primera casilla libre manualmente
                        for j in range(10):
                            if tablero_disparos[i, j] == " ":
                                print(f"El ordenador dispara a {chr(i + 65)}{j + 1}")
                                return i, j 
                
            

class Tablero:
    def __init__(self, id_jugador, barcos):
        self.id_jugador = id_jugador # para saber a quién pertenece el tablero
        self.tablero = np.full((10, 10), " ", dtype=str) # creo tableri vacío de 10x10 # en este tablero es donde se colocan barcos
        self.posiciones_barcos = {}  # aquí guardaremos las coordenadas reales de cada barco
        self.tablero_disparos = np.full((10, 10), " ", dtype=str) # el tablero que verá el rival, solo relfeja los disparos, nunca muestra los barcos colocados
        self.barcos = barcos # es un diccionario con los barcos
        self.colocar_barcos() # coloco los barcos en el tablero real
        self.tablero_original = self.tablero.copy() # guardar una copia del tablero con los barcos intactos

    # voy a colocar los barcos:

    def colocar_barcos(self):
        ''' creo un método que haga que cada barco esté dentro del tablero,
        que no se solape con otros, y que tenga orientación horizontal o vertical '''
        for nombre, info in self.barcos.items(): # recorro cada tipo de barco del diccionario en el que nombre es la clave e info el valor asociado
            tam = info["tamano"] # número de casillas que ocupa el barco
            cant = info["cantidad"] # cuántas unidades de ese barco hay
            letra = nombre[0] # símbolo del barco (primera letra del nombre) # cojo la primera letra del nombre del barco para usarlo como símbolo para representarlo en el tablero # Porque el tablero es una matriz 10×10 y cada casilla solo puede contener un carácter. Si intentara poner "Submarino" entero, rompería el formato del tablero.
            
            if letra not in self.posiciones_barcos:
                self.posiciones_barcos[letra] = []  # cada tipo de barco tiene una lista de barcos individuales

            for _ in range(cant): # ahora coloco tantas unidades como sea la 'cantidad'
                colocado = False # 'colocado' empieza en False porque el barco todavía no está posicionado
                while not colocado: # mientras no encuentre una posición válida, se sigue probando
                    orient = random.choice(["H", "V"]) # elijo aleatoriamente la orientación horizontal o vertical
                    fila = random.randint(0, 9) # elijo una fila inicial aleatoria dentro del tablero
                    col = random.randint(0, 9) # elijo una columna inicial aleatoria dentro del tablero
                    if orient == "H": # primero compruebo que el barco cabe horizontalmente:
                        if col + tam <= 10 and np.all(self.tablero[fila, col:col+tam] == " "): # la col más el tam debe ser <= 10 para no salirnos del tablero # y, A LA VEZ,# compruebo que todas las casillas estén vacías 
                            coords = []
                            for c in range(col, col+tam):
                                self.tablero[fila, c] = letra
                                coords.append((fila, c))
                            self.posiciones_barcos[letra].append(coords)
                            colocado = True
                    else: # si la orientación es vertical, compruebo que el barco cabe verticalmente:
                        if fila + tam <= 10 and np.all(self.tablero[fila:fila+tam, col] == " "):
                            coords = []
                            for f in range(fila, fila+tam):
                                self.tablero[f, col] = letra
                                coords.append((f, col))
                            self.posiciones_barcos[letra].append(coords)
                            colocado = True

    
    # voy a crear un método para mostrar los tableros:
    '''me sirve para ver el tablero con coordenadas y la cuadrícula
    para este juego necesito dos versiones: una para el tablero real y
    otra para mostrar el tablero de disparos (lo que ve el rival)'''
    def mostrar(self, modo="real"): # Muestra el tablero en consola, modo "real" muestra el tablero con barcos y modo "disparos" muestra el tablero con los disparos hechos
        if modo == "real": # elijo el tablero que quiero printear
            tablero_a_mostrar = self.tablero
        else:
            tablero_a_mostrar = self.tablero_disparos

        encabezado = "   |" + "|".join(f"{i:^3}" for i in range(1, 11)) + "|"
        print(encabezado)
        print("   +" + "---+" * 10) # pongo para que salga el tablero como una cuadrícula (este crea la cuadrícula superior)
        
        for i in range(10): # printeo cada fila con su número delante ## Recorre cada fila del tablero, y con el join construye una cadena con todas sus casillas separadas por espacios, y muéstrala junto al número de fila para que el tablero quede bien formateado ##
            letra_fila = chr(65 + i)  # convierto el índice de fila en letra
            fila_str = f" {letra_fila} |" # pongo una barra vertical para separar el nombre de las filas del resto
            for j in range(10): # j como índice de la columna
                celda = tablero_a_mostrar[i, j] # obtengo el contenido de la casilla en [fila i, columna j]
                contenido = self.colorear(celda, modo, i, j)
                fila_str += contenido + "|"
            print(fila_str) # printeo la fila completa ya construida
            print("   +" + "---+" * 10) # printeo la línea inferior de la cuadrícula para esa fila

    def colorear(self, celda, modo, fila=None, col=None):
        reset = "\033[0m"
        blanco = "\033[1;97m"
        rojo = "\033[1;91m"
        fondo_azul = "\033[44m"
        fondo_verde = "\033[42m"
        fondo_gris = "\033[100m"
    
        if celda == " ": # agua sin disparar
            return f"{fondo_azul}   {reset}"
        if celda == "O": # agua disparada
            return f"{fondo_azul}{blanco} O {reset}"
        if celda == "X":  # tocado pero NO hundido
            return f"{fondo_verde}{rojo} X {reset}"
        if celda == "H":  # hundido → H roja con fondo gris
            return f"{fondo_gris}{rojo} H {reset}"
        if modo == "real": # barco intacto (solo en modo real)
            return f"{fondo_verde}{blanco} {celda} {reset}"
        return f"{fondo_azul}   {reset}" # seguridad

 
    def disparar(self, tablero_rival, jugador, fila=None, columna=None):
        ''' voy a crear un método disparar que gestionará
        cuando los jugadores hagan un disparo al tablero del rival'''
        while True:
            if jugador.tipo == "maquina": # si dispara la máquina, genera coordenadas automáticamente
                fila, columna = jugador.coordenadas(self.tablero_disparos)
            if self.tablero_disparos[fila, columna] != " ": # si ya había un disparo en tablero_disparos, repetir
                if jugador.tipo == "jugador":
                    return "⚠️Ya disparaste ahí. Prueba otra coordenada⚠️"
                else:
                    fila, columna = jugador.coordenadas(self.tablero_disparos) # La máquina simplemente vuelve a intentar
                    continue
            if tablero_rival.tablero[fila, columna] in ("X", "O"): # si en el tablero real del rival ya había X u O → repetir
                if jugador.tipo == "jugador":
                    return "⚠️Esa casilla ya fue disparada antes⚠️"
                else:
                    fila, columna = jugador.coordenadas(self.tablero_disparos)
                    continue
                
            if tablero_rival.tablero[fila, columna] != " ": # impacto
                letra_original = tablero_rival.tablero[fila, columna]
                barco_tocado = None
                for barco in tablero_rival.posiciones_barcos[letra_original]: # identificar qué barco concreto ha sido tocado
                    if (fila, columna) in barco:
                        barco_tocado = barco
                        break
                self.tablero_disparos[fila, columna] = "X"
                tablero_rival.tablero[fila, columna] = "X"
                jugador.ultima_fila = fila
                jugador.ultima_columna = columna
                
                if self.barco_hundido(tablero_rival, barco_tocado):
                    self.marcar_barco_hundido(tablero_rival, barco_tocado)
                    if jugador.tipo == "jugador":
                        return f"🔥¡¡Tocado y hundido!!🔥"
                    else:
                        return f"🔥La máquina hundió tu barco en {chr(fila + 65)}{columna + 1}🔥"

                if jugador.tipo == "jugador": # solo tocado
                    return f"💥¡¡Tocado!!💥"
                else:
                    return f"💥La máquina te dio en {chr(fila + 65)}{columna + 1}💥"
                
            else: # agua
                self.tablero_disparos[fila, columna] = "O"
                tablero_rival.tablero[fila, columna] = "O"
                jugador.ultima_fila = fila
                jugador.ultima_columna = columna
                if jugador.tipo == "jugador":
                    return f"💧¡¡Agua!!💧"
                else:
                    return f"💧La máquina falló en {chr(fila + 65)}{columna + 1}💧"
   
   
    def barco_hundido(self, tablero_rival, barco):
        for (f, c) in barco:
            if tablero_rival.tablero[f, c] != "X":
                return False
        return True  # no queda ninguna letra del barco, así que hundido


    def todos_hundidos(self):
        for fila in self.tablero:
            for casilla in fila:
                if casilla not in ("H", "O", " "):
                    return False
        return True


    def marcar_barco_hundido(self, tablero_rival, barco):
            for (f, c) in barco:
                tablero_rival.tablero[f, c] = "H"   # barco hundido en tablero real
                self.tablero_disparos[f, c] = "H"  # barco hundido en tablero de disparos