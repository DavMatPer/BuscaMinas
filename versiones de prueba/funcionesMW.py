
import random as rd

# Funciones para el juego
#! Función para ingresar dimensión
def validar_dim(dim: str, tipoDim : str):
    while not (dim.isdigit()) or (int(dim) < 0):
        print("Dimensión incorrecta")
        dim = input(f'Defina el {tipoDim}: ')
    return dim

#! Función para crear el campo
def crearCoord(dim : tuple):
    alto, ancho = dim
    sisCoord = []
    for j in range(alto):
        fila = []
        for i in range(ancho):
            tupla = (j,i)
            fila.append(tupla)

        sisCoord.append(fila)
    return sisCoord

#! Función crear campo

def crearCampo( dim : tuple):
    alto, ancho = dim
    campo = []
    for j in range(alto):
        campo.append(['/'] * ancho)
    return campo


#! Función para mostrar el campo
def mostrarCampo(campo : list):
    for i in campo:
        print(i)
    print('')


#! Función para seleccionar
def seleccion(dim : tuple):
    alto, ancho = dim
    print(f"Las coordendas son:\n  Desde 1 hasta {alto} hacia arriba para Y\n  Desde 1 hasta {ancho} hacia la derecha para X")
    # El usuario puede ingresar numero entre 1 y alto empezando desde abajo
    userY = input("Ingrese coordenada y: ")
    while  not( userY.isdigit() and 0 <= (alto - int(userY)) < alto ):
        print("Coordenada fuera de rango")
        userY = input("Ingrese coordenada y: ")
    #luego del while lo que ingresó el usuario es válido
    #se puede hacer la conversión a int
    coordY = alto - int(userY)

    userX = input("Ingrese coordenada x: ") # El usuario puede ingresar numero entre 1 y ancho, empezando desde la izquierda
    while  not( userX.isdigit() and 0 <= (int(userX) - 1) < ancho ):
        print("Coordenada fuera de rango")
        userX = input("Ingrese coordenada x: ")
    coordX = int(userX) - 1
    

    tupla = ( coordY , coordX )   # son las coordenadas elegidas
    
    return(tupla)

#! Función para validar acción
def sel_action():
    action = input("Para señalar mina (s) y para cavar casilla (c): ")
    while action != 's' and action != 'c':
        print("Acción inválica")
        action = input("Para señalar mina (s) y para cavar casilla (c): ")
    return action


#! Función para señalar la mina
def pointOut(identificadas: set,par: tuple, campo : list):  # Si la casilla se identifico, se quita y si no, se identifica
        j, i = par
        if par in identificadas:  # Si esta ya señalada se quita
            identificadas.remove(par)
            campo[j][i] = '/'

        else:  # Si no esta señalada se señala
            identificadas.add(par)
            campo[j][i] = '!'

        return

#! Función para valorar casilla
def valorar(datos: tuple ,par: tuple, dim : tuple, campo : list):    # Analizará si el par no fue visitado, si no fue procederá a analizar su valor.
        j , i = par
        alto, ancho = dim
        visitadas, identificadas, valores = datos

        if par in identificadas:
            return

        if par in visitadas:
            return    # Termina la ejecución y no devuelve nada
        if 0 <= j < alto and 0 <= i < ancho:
            visitadas.add(par)  # Añade el par a visitadas

        for valor in range(len(valores)):  # Busquedas por indice en valores, en este caso índices es igual al valor de la lista        
            if par in valores[valor] :  # Si el par esta en la lista del indice 2 entonces el valor es 2
                
                campo[j][i] = str(valor)  # Se coloca en el campo el valor de la casilla
                
                if valor == 0:
                
                    cercanas = [ (j-1,i-1) , (j-1,i) , (j-1,i+1) , (j,i-1) ,
                            (j,i+1) , (j+1,i-1) , (j+1,i) , (j+1,i+1) ]    # Casillas alrededor de el par con valor cero
        
                    for cercana in cercanas:
                        a , b = cercana
                        if 0 <= a < alto and 0 <= b < ancho:
                            valorar(datos, cercana, dim, campo)   # Recursión de la función para las tuplas, no se hace una recursión infinita porque
                                        # si ya fue visitada no se para la función hastes de la
        
        return   # Este return no es necesario porque no devuelve nada               


# ! EScribir minas 
def actualizar_datos(datos: tuple):
    visitadas, identificadas, dim, minas = datos
    with open("guardado.txt", "w") as file:
        # Escribir el conjunto de casillas ya seleccionadas
        file.write(f"{visitadas}\n")

        # Escribir identificadas
        file.write(f'{identificadas}\n')



        # Escribir altura y ancho

        file.write(f'{dim}\n')
        
        # Escribir minas

        file.write(f'{minas}')

#! Transformar datos guardados a datos para jugar
def strAcolec(setStr : str):
    
    if setStr == 'set()':
        return set()
    elif setStr.isdigit():
        return int(setStr)
    
    else:
        def crearCoord(coordNS : str):
            coordN = []
            for carc  in coordNS:
                coordN.append(int(carc))
            return coordN
        coordYS = setStr[2::4]  # Str
        coordY = crearCoord(coordYS)
        coordXS = setStr[3::4]   #Str
        coordX = crearCoord(coordXS)
        if '{' not in setStr:
            listReal = []
            for i in range (len(coordY)):
                coord = (coordY[i],coordX[i])
                listReal.append(coord)
            return listReal
        else:
            setReal = set()
            for i in range (len(coordY)):
                coord = (coordY[i],coordX[i])
                setReal.add(coord)
            return setReal

#! Función para determinar casillas cercanas a minas
def veciMina(conj : set , dim : tuple):
    alto, ancho = dim
    vecindad = []  #Lista de todas las coordenadas vecinas de almenos una bomba
                #Si una coordenada es vecina de más de una bomba se repite

    for coord in conj:
        # Cada elemento de la lista es una tupla (j,i)
        j , i = coord
        cercanas = [ (j-1,i-1) , (j-1,i) , (j-1,i+1) , (j,i-1) ,  # Coordenadas alrdedor de coord
                (j,i+1) , (j+1,i-1) , (j+1,i) , (j+1,i+1) ]
        # Se tienen los pares alrededor de la mina

        for cercana in cercanas:
            # Si el par cumple con las condiciones para estar en el campo y cer vecino de mina se añade a vecindad
            # Condiciones: 
            # Debe estar en el campo (tener j o i dentro del rango) Si esta en rango el par existe en coordenadas
            # La coordenada no debe ser una mina (la mina no puede tomar valor)
            a , b = cercana
            if  (0 <= a < alto) and (0 <= b < ancho)  and (cercana not in conj): 
                
                vecindad.append(cercana)
            
    return(vecindad)

# Crear lista valores par guardar los valores de cada casilla, el valor indica las minas al alrededor de ello
# Una casilla puede tener entre 0 y 8 minas a su alrededor, valor = [0,8]
#                ind
# valores = [ [val1, val2, .....]]  ind == calor de casilla,  ind max = 8

valores = [[],[],[],[],[],[],[],[],[]]
