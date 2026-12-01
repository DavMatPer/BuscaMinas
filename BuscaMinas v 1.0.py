
# Elementos que quiero mejorar  
#! meta               
#* Meta cumplida
#! 1_ Que el primer tiro siempre sea salva
#* 2_ Poder desactivar minas, ya desactive las minas tiene un error que no se puede desseñalar, pero ahi veremos
#! 3_ Si la casilla tiene a su alrededor desactivadas las minas que debe de tener escarvar todo automáticamente
#! 4_ Pistas (limitadas y con condiciones)

import random as rd

# Ingresar dimensiones del campo
alto = int(input("Defina el alto: "))
ancho = int(input("Defina el ancho: "))
print("")

# Cantidad de minas (15% del área)
cantMinas = int(alto * ancho * 0.15)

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

def mostrarCampo():
    for i in campo:
        print(i)
    print('')

# Crear el sistema de coordenadas
# Útil para organizar el campo y los valores

sisCoord = []   # lista[j][i] j cantidad de filas, i cantidad de coordenadas (j,i) que existen en la fila

for j in range(alto):
    fila = []
    for i in range(ancho):
        tupla = (j,i)
        fila.append(tupla)

    sisCoord.append(fila)

# Seleccionar posiciones aleatorias de las bombas
minas = set()    # Conjunto porque no admite elementos repetidos

while len(minas) < cantMinas :
    j = rd.randrange(alto)
    i = rd.randrange(ancho)

    tupla = (j , i)

    minas.add(tupla)

def veciMina(listCoord):  
    vecindad = []  #Lista de todas las coordenadas vecinas de almenos una bomba
                #Si una coordenada es vecina de más de una bomba se repite

    for coord in listCoord:
        # Cada elemento de la lista es una tupla (j,i)
        j , i = coord
        tuplas = [ (j-1,i-1) , (j-1,i) , (j-1,i+1) , (j,i-1) ,  # Coordenadas alrdedor de coord
                (j,i+1) , (j+1,i-1) , (j+1,i) , (j+1,i+1) ]
        # Se tienen los pares alrededor de la mina

        for tupla in tuplas:
            # Si el par cumple con las condiciones para estar en el campo y cer vecino de mina se añade a vecindad
            # Condiciones: 
            # Debe estar en el campo (tener j o i dentro del rango) Si esta en rango el par existe en coordenadas
            # La coordenada no debe ser una mina (la mina no puede tomar valor)
            a , b = tupla
            if  (0 <= a < alto) and (0 <= b < ancho)  and (tupla not in minas): 
                
                vecindad.append(tupla)
            
    return(vecindad)


# Crear lista valores par guardar los valores de cada casilla, el valor indica las minas al alrededor de ello
# Una casilla puede tener entre 0 y 8 minas a su alrededor, valor = [0,8]
#                ind
# valores = [ [val1, val2, .....]]  ind == calor de casilla,  ind max = 8

valores = [[],[],[],[],[],[],[],[],[]]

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

#Ya se tiene lo necesario para jugar
# Campo, coordenadas del campo para inentificar, minas con coordenas, valores de cada casilla no mina

# JUEGO:
# El juego es cíclico, hasta que se pierde (se selecciona una mina) 
# O se gana (se seleccionan todas menos las minas) = (la cantidad de casillas ocultas son la misma que las minas, si no se ha perdido)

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

    # El usuario puede ingresar numero entre 1 y ancho, empezando desde la izquierda
    userX = input("Ingrese coordenada x: ") 
    while  not( userX.isdigit() and 0 <= (int(userX) - 1) < ancho ):
        print("Coordenada fuera de rango")
        userX = input("Ingrese coordenada x: ")
    coordX = int(userX) - 1
    

    tupla = ( coordY , coordX )   # son las coordenadas elegidas
    
    return(tupla)

casillaOcult = 0
# Contar la cantidad de casillas que quedan sin descubrir
for fila in campo:
    
    casillaOcult += fila.count('/') 

# Ahora si Empieza el juego
mostrarCampo()

print('Encuentra todas las minas, pero cuidado no las toque que pueden explotar.\nSuerte aventurero.\n')

print("Cantidad de minas: ", cantMinas )
print('') 
print(minas)
action = input("Para señalar mina (s) y para cavar casilla (c): ")
par = seleccion()  # Seleccionar las coordenadas
print('')

perder = 0
if par in minas and action == "c":
    perder += 1

identificadas = set()  # Esta afuera porque si está dentro del while se formatea

while perder == 0 and (len(minas) != casillaOcult) and (identificadas != minas ):
    j , i = par
    visitadas = set()   # Conjunto no admite elementos dobles

    def pointOut(tupla):  # Si la casilla se identifico, se quita y si no, se identifica
        j, i = tupla
        if tupla in identificadas:  # Si esta ya señalada se quita
            identificadas.remove(tupla)
            campo[j][i] = '/'

        else:  # Si no esta señalada se señala
            identificadas.add(tupla)
            campo[j][i] = '!'

        return
    
    def valorar(par):    # Analizará si el par no fue visitado, si no fue procederá a analizar su valor.
        j , i = par

        if par in visitadas:
            return    # Termina la ejecución y no devuelve nada
        visitadas.add(par)  # Añade el par a visitadas

        for valor in range(len(valores)):  # Busquedas por indice en valores, en este caso índices es igual al valor de la lista        
            if par in valores[valor] :  # Si el par esta en la lista del indice 2 entonces el valor es 2
                
                campo[j][i] = str(valor)  # Se coloca en el campo el valor de la casilla
                
                if valor == 0:
                
                    tuplas = [ (j-1,i-1) , (j-1,i) , (j-1,i+1) , (j,i-1) ,
                            (j,i+1) , (j+1,i-1) , (j+1,i) , (j+1,i+1) ]    # Casillas alrededor de el par con valor cero
        
                    for tupla in tuplas:
                        a , b = tupla
                        if 0 <= a < alto and 0 <= b < ancho:
                            valorar(tupla)   # Recursión de la función para las tuplas, no se hace una recursión infinita porque
                                        # si ya fue visitada no se para la función hastes de la
        
        return   # Este return no es necesario porque no devuelve nada               

    if action  == 's' and not(campo[j][i].isdigit()):
        pointOut(par)
    elif action == 'c':
        valorar(par)

    mostrarCampo()

    # Recontar las casillas no descubiertas
    casillaOcult = 0
    for fila in campo:
        casillaOcult += fila.count('/') + fila.count('!')  #* Las casilla ocultas son aquellas que no se ven

    # Este if es para cancelar la ultima selección si ya se ganó
    if (len(minas) == casillaOcult) or (identificadas == minas) :
        perder = -1
    else:
        print("Cantidad de minas: ", cantMinas - len(identificadas))     # Mostrar la cantidad de minas
        print('')
        action = input("Para señalar mina (s) y para cavar casilla (c): ")
        par = seleccion()
        print('')
        
        if par in minas and campo[j][i] == '/':
            perder += 1


        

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


