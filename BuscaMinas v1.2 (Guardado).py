
import random as rd





# Funciones para el juego
#! Función para ingresar dimensión
def validar_dim(dim: str, tipoDim : str):
    while not (dim.isdigit()) or (int(dim) < 0):
        print("Dimensión incorrecta")
        dim = input(f'Defina el {tipoDim}: ')
    return dim

#! Función para crear el campo
def crearCoord():
    for j in range(alto):
        fila = []
        for i in range(ancho):
            tupla = (j,i)
            fila.append(tupla)

        sisCoord.append(fila)

#! Función para mostrar el campo
def mostrarCampo():
    for i in campo:
        print(i)
    print('')


#! Función para seleccionar
def seleccion():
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

identificadas = set()
#! Función para señalar la mina
def pointOut(tupla: tuple):  # Si la casilla se identifico, se quita y si no, se identifica
        j, i = tupla
        if tupla in identificadas:  # Si esta ya señalada se quita
            identificadas.remove(tupla)
            campo[j][i] = '/'

        else:  # Si no esta señalada se señala
            identificadas.add(tupla)
            campo[j][i] = '!'

        return

# Crear conjunto de posiciones ya seleccionadas por el jugador
visitadas = set()
#! Función para valorar casilla
def valorar(par: tuple):    # Analizará si el par no fue visitado, si no fue procederá a analizar su valor.
        j , i = par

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
                            valorar(cercana)   # Recursión de la función para las tuplas, no se hace una recursión infinita porque
                                        # si ya fue visitada no se para la función hastes de la
        
        return   # Este return no es necesario porque no devuelve nada               


# ! EScribir minas 
def actualizar_datos():
    with open("guardado.txt", "w") as file:
        # Escribir el conjunto de casillas ya seleccionadas
        file.write(f"{visitadas}\n")

        # Escribir identificadas
        file.write(f'{identificadas}\n')



        # Escribir altura y ancho

        file.write(f'{altoS}\n{anchoS}\n')
        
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
def veciMina(listCoord):  
    vecindad = []  #Lista de todas las coordenadas vecinas de almenos una bomba
                #Si una coordenada es vecina de más de una bomba se repite

    for coord in listCoord:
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
            if  (0 <= a < alto) and (0 <= b < ancho)  and (cercana not in minas): 
                
                vecindad.append(cercana)
            
    return(vecindad)

# Crear lista valores par guardar los valores de cada casilla, el valor indica las minas al alrededor de ello
# Una casilla puede tener entre 0 y 8 minas a su alrededor, valor = [0,8]
#                ind
# valores = [ [val1, val2, .....]]  ind == calor de casilla,  ind max = 8

valores = [[],[],[],[],[],[],[],[],[]]

action = 'o'


with open('guardado.txt', 'r') as file:
    linea = file.readline()

#if True:
if linea == 'finalizado':
    print("Inicio de Juego\n")
        # Ingresar dimensiones del campo
    altoS = input("Defina el alto: ")
    alto = int(validar_dim(altoS, 'alto'))
    anchoS = input('Defina el ancho: ')
    ancho = int(validar_dim(anchoS, 'ancho'))
    print("")

    # Cantidad de minas (15% del área)
    cantMinas = int(alto * ancho * 0.16)

    # Crear campo Minas ocultas

    #     X 
    # Y      0    1     2     3 
    # 0     0,0  0,1   0,2    0,3
    # 1     1,0  1,1   1,2    1,3
    # 2     2,0  2,1   2,2    2,3
    # 3     3,0  3,1   3,2    3,3

    campo = []    # lista = [ [0,1] ,  [0,1] ]   lista[j][i] j: coordenada alto, i coordenada ancho

    for j in range(alto):
        campo.append(['/'] * ancho)



    # Crear el sistema de coordenadas
    # Útil para organizar el campo y los valores

    sisCoord = []   # lista[j][i] j cantidad de filas, i cantidad de coordenadas (j,i) que existen en la fila

    crearCoord()
    mostrarCampo()

    print('Encuentra todas las minas, pero cuidado no las toque que pueden explotar.\nSuerte aventurero.\n')

    print("Cantidad de minas: ", cantMinas )
    print('') 
    action = sel_action()
    par = seleccion()  # Seleccionar las coordenadas
    print('')


    #* Bucle para no crear las minas hasta que no se cave, mantener el primer tiro salvo
    while (action == 's') or (par in identificadas):

        if action == 's':
            pointOut(par)
        mostrarCampo()

        print("Cantidad de minas: ", cantMinas - len(identificadas) )
        print('') 
        action = sel_action()
        par = seleccion()  # Seleccionar las coordenadas
        print('')

    # Seleccionar posiciones aleatorias de las bombas
    minas = set()    # Conjunto porque no admite elementos repetidos

    while len(minas) < cantMinas :
        j = rd.randrange(alto)
        i = rd.randrange(ancho)
        tupla = (j , i)
        if tupla != par:
            minas.add(tupla)

    actualizar_datos()

    adyacentes = veciMina(minas)

    for fila in sisCoord:
        for tupla in fila:

            #se busca la tupla en sisCoord
            #si la tupla no esta cerca de bombas vale cero, una bomba no esta cerca de ella => tupla no debe estar en minas
            #si esta en adyacente se cuenta cuantas veces se repite y se añade a la lista de ese índice
            
            if (tupla not in adyacentes) and (tupla not in minas):
                valores[0].append(tupla)
            elif tupla in adyacentes:

                valor = adyacentes.count(tupla)
                valores[valor].append(tupla)
    del tupla    
    del sisCoord
    del adyacentes

    
else:
    print("Reanudación de Juego\n")

    with open('guardado.txt', 'r') as file:
        datos = file.readlines()
    for i in range(len(datos)):
        
        datos[i] = datos[i].replace(' ','')
        datos[i] = datos[i].replace(',','')
        datos[i] = datos[i].replace('\n','')
        
        datos[i] = strAcolec(datos[i])
        
    
    
    visitadas, identificadas, alto, ancho , minas = datos

    altoS = str(alto) ; anchoS = str(ancho)
    cantMinas = len(minas)

    # Crear el sistema de coordenadas
    # Útil para organizar el campo y los valores

    sisCoord = []   # lista[j][i] j cantidad de filas, i cantidad de coordenadas (j,i) que existen en la fila

    crearCoord()

    adyacentes = veciMina(minas)

    for fila in sisCoord:
        for tupla in fila:

            #se busca la tupla en sisCoord
            #si la tupla no esta cerca de bombas vale cero, una bomba no esta cerca de ella => tupla no debe estar en minas
            #si esta en adyacente se cuenta cuantas veces se repite y se añade a la lista de ese índice
            
            if (tupla not in adyacentes) and (tupla not in minas):
                valores[0].append(tupla)
            elif tupla in adyacentes:

                valor = adyacentes.count(tupla)
                valores[valor].append(tupla)
    


    # crear el campo
    campo = []
    for j in range(alto):
        campo.append(['/'] * ancho)

    for j in range(alto):
        for i in range(ancho):
            par = (j, i)
            if par in visitadas:
                for valor in valores:
                    if par in valor:
                        ind = valores.index(valor)
                        campo[j][i] = str(ind)
            elif par in identificadas:
                campo[j][i] = '!'







#Ya se tiene lo necesario para jugar
# Campo, coordenadas del campo para inentificar, minas con coordenas, valores de cada casilla no mina

# JUEGO:
# El juego es cíclico, hasta que se pierde (se selecciona una mina) 
# O se gana (se seleccionan todas menos las minas) = (la cantidad de casillas ocultas son la misma que las minas, si no se ha perdido)

casillaOcult = 0
# Contar la cantidad de casillas que quedan sin descubrir
for fila in campo:
    
    casillaOcult += fila.count('/') + fila.count('!')

perder = 0
j , i = par   # Defini coordenadas internas de par

while perder == 0 :
    
    # visitadas = set()   # Conjunto no admite elementos dobles

    
    if action == 's' and not(campo[j][i].isdigit()):
        pointOut(par)
    elif action == 'c' and (par in visitadas):
        # Esta condición es para cavar alrededor de una casilla que ya están señaladas las minas alrededor de ella
        cercanas = [ (j-1,i-1) , (j-1,i) , (j-1,i+1) , (j,i-1) ,
                            (j,i+1) , (j+1,i-1) , (j+1,i) , (j+1,i+1) ]
        todas_ident = 0
        # Iteración para verificar que ya esten todas las minas cercanas señaladas
        for cercana in cercanas:
            if cercana in identificadas:
                todas_ident +=1
        # Si todas o más estan señaladas se cava alrededor
        if int(campo[j][i]) <= todas_ident:
            for cercana in cercanas:
            
                # Condicional para perder si hay alguna mina cercana no señalada
                if (cercana in minas) and (cercana not in identificadas):
                    perder += 1
                
                # Condicional para si está seleccionada una casilla que no es mina deseleccionarla
                elif (cercana in identificadas) and (cercana not in minas):
                    pointOut(cercana)
                # valorar no altera el campo si la coordenada es mina
                valorar(cercana)
    elif action == 'c':   # and (par not in minas):
        valorar(par)

    actualizar_datos()

    mostrarCampo()

    # Recontar las casillas no descubiertas
    casillaOcult = 0
    for fila in campo:
        casillaOcult += fila.count('/') + fila.count('!')  #* Las casilla ocultas son aquellas que no se ven

    if perder != 0:
        print()
    # Este elif es para cancelar la ultima selección si ya se ganó
    elif (len(minas) == casillaOcult) or (identificadas == minas) :
        perder = -1
    else:
        print("Cantidad de minas: ", cantMinas - len(identificadas))     # Mostrar la cantidad de minas
        print('')
        action = sel_action()
        par = seleccion()
        print('')
        
        j , i = par  # DEfinir coordenadas internas de par
        if (action == 'c') and (par in minas) and campo[j][i] == '/':
            perder += 1

with open('guardado.txt', 'w') as file:
    file.write('finalizado')

if perder < 1 :
    print("¡¡¡Felicidades has ganado!!!")
    print("Prueba con un campo más grande y demuestra que eres un experto buscador de minas",)
else:
    for mina in minas:
        j , i = mina
        campo[j][i] = '@'

    mostrarCampo()
    print('')
    print("¡¡¡Has perdido!!!")
    print("Sigue practicando hasta volverte un maestro")

print('')


