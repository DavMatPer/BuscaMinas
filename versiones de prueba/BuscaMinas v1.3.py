
import random as rd

import funcionesMW as mw

visitadas = set()
identificadas = set()

valores = [[],[],[],[],[],[],[],[]]

action = 'o'


with open('guardado.txt', 'r') as file:
    linea = file.readline()

#if True:
if linea == 'finalizado':
    print("Inicio de Juego\n")
        # Ingresar dimensiones del campo
    altoS = input("Defina el alto: ")
    alto = int(mw.validar_dim(altoS, 'alto'))
    anchoS = input('Defina el ancho: ')
    ancho = int(mw.validar_dim(anchoS, 'ancho'))
    print("")

    dim = alto, ancho

    # Cantidad de minas (15% del área)
    cantMinas = int(alto * ancho * 0.16)

    # Crear campo Minas ocultas

    #     X 
    # Y      0    1     2     3 
    # 0     0,0  0,1   0,2    0,3
    # 1     1,0  1,1   1,2    1,3
    # 2     2,0  2,1   2,2    2,3
    # 3     3,0  3,1   3,2    3,3

    campo = mw.crearCampo(dim)


    # Crear el sistema de coordenadas
    # Útil para organizar el campo y los valores

    sisCoord = mw.crearCoord(dim)
    mw.mostrarCampo(campo)

    print('Encuentra todas las minas, pero cuidado no las toque que pueden explotar.\nSuerte aventurero.\n')

    print("Cantidad de minas: ", cantMinas )
    print('') 
    action = mw.sel_action()
    par = mw.seleccion(dim)  # Seleccionar las coordenadas
    print('')


    #* Bucle para no crear las minas hasta que no se cave, mantener el primer tiro salvo
    while (action == 's') or (par in identificadas):

        if action == 's':
            mw.pointOut(par, campo)
        mw.mostrarCampo(campo)

        print("Cantidad de minas: ", cantMinas - len(identificadas) )
        print('') 
        action = mw.sel_action()
        par = mw.seleccion(dim)  # Seleccionar las coordenadas
        print('')

    # Seleccionar posiciones aleatorias de las bombas
    minas = set()
    while len(minas) < cantMinas :
        j = rd.randrange(alto)
        i = rd.randrange(ancho)
        tupla = (j , i)
        if tupla != par:
            minas.add(tupla)

    datos = visitadas, identificadas, dim , minas

    mw.actualizar_datos(datos)

    adyacentes = mw.veciMina(minas, dim)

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
    del adyacentes\
    
    j , i = par  # definir coordenadas intrnas de par

    
else:
    print("Reanudación de Juego\n")

    with open('guardado.txt', 'r') as file:
        datos = file.readlines()
    print(datos)
    for i in range(len(datos)):
        
        datos[i] = datos[i].replace(' ','')
        datos[i] = datos[i].replace(',','')
        datos[i] = datos[i].replace('\n','')
        
        datos[i] = mw.strAcolec(datos[i])
        
    
    
    visitadas, identificadas, alto, ancho , minas = datos
    dim = alto, ancho
    altoS = str(alto) ; anchoS = str(ancho)
    cantMinas = len(minas)


    # Crear el sistema de coordenadas
    # Útil para organizar el campo y los valores

    sisCoord = []   # lista[j][i] j cantidad de filas, i cantidad de coordenadas (j,i) que existen en la fila

    mw.crearCoord(dim)

    adyacentes = mw.veciMina(minas, dim)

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
    campo = mw.crearCampo(dim)

    for visita in visitadas:
        j, i = visita
        for valor in valores:
            if visita in valor:
                ind = valores.index(valor)
                campo[j][i] = str(ind)

    for ident in identificadas:
        j, i = ident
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


while perder == 0 :
    
    # visitadas = set()   # Conjunto no admite elementos dobles
    datos1 = visitadas, identificadas, dim, minas
    datos2 = visitadas, identificadas, valores
    
    if action == 's' and not(campo[j][i].isdigit()):
        mw.pointOut(identificadas, par, campo)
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
                    mw.pointOut(identificadas, cercana, campo)
                # valorar no altera el campo si la coordenada es mina
                datos2 = visitadas, identificadas, valores
                mw.valorar(datos2, cercana, dim, campo)
    elif action == 'c':   # and (par not in minas):
        mw.valorar(datos2, par, dim, campo)

    mw.actualizar_datos(datos1)

    mw.mostrarCampo(campo)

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
        action = mw.sel_action()
        par = mw.seleccion(dim)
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

    mw.mostrarCampo()
    print('')
    print("¡¡¡Has perdido!!!")
    print("Sigue practicando hasta volverte un maestro")

print('')


