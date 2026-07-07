"FUNCIONES DE VALIDACIONES"
def son_caracteres(cadena:str):
    """
    Esta funcion validad si una cadena esta solamente compuesta por letras mayusuculas y minusculas
    """
    bandera_caracter = False
    for caracter in cadena: #recorre la cadena
        bandera_caracter = False
        if(ord(caracter) >= 65 and ord(caracter) <= 90) or (ord(caracter) >= 97 and ord(caracter) <= 122):#verifica si su valor entero entra en el rango solicitado
            bandera_caracter = True
        else:
            bandera_caracter = False
            break
    return bandera_caracter

def validar_genero(cadena:str):
    """
Esta funcion valida un genero M/F/X
    """
    bandera = False
    longitud = len(cadena)
    if longitud == 1:
        for caracter in cadena:
            if(ord(caracter) >= 65 and ord(caracter) <= 90) or (ord(caracter) >= 97 and ord(caracter) <= 122):
                if (ord(caracter) == 77 or ord(caracter) == 70 or ord(caracter) == 88 or ord(caracter) == 109 or ord(caracter) == 102 or ord(caracter) == 120):
                    bandera = True
            else:
                bandera = False
    else:
        bandera = False
         
    return bandera

def es_int(cad:int):
    """
    Esta funcion valida si una cadena esta compuesta solamente de numeros enteros
    Retorna: Un valor booleano dependiendo si el parametro es un numero entero o no
    """
    bandera_numero = False
    for caracter in cad: #recorre la cadena
        bandera_numero = False
        if (ord(caracter) >= 48 and ord(caracter) <= 57):#verifica si su valor entero entra en el rango marcado
            bandera_numero = True
        else:
            bandera_numero = False
            break
    return bandera_numero

def nota_1_10(cad:int):
    """
    Esta funcion valida notas del 1 al 10
    Retorna: Un valor booleano dependiendo si el parametro es un numero entero y se encuentra en el rango 1-10
    """
    bandera_numero = False
    for caracter in cad: #recorre la cadena
        bandera_numero = False
        if (ord(caracter) >= 48 and ord(caracter) <= 57):#verifica si su valor entero entra en el rango marcado
            bandera_numero = True
        else:
            bandera_numero = False
            break
    if bandera_numero == True:
        numero = int(cad)
        if numero < 1 or numero > 10:
            bandera_numero = False
    return bandera_numero

def apellido_nombre(cadena:str):
    """
    Esta funcion validad si una cadena esta solamente compuesta por letras mayusuculas y minusculas
    retorna: Un valor booleano dependiendo si el parametro esta compuesto por letras y espacios
    """
    bandera_caracter = False
    for caracter in cadena: #recorre la cadena
        bandera_caracter = False
        if(ord(caracter) >= 65 and ord(caracter) <= 90) or (ord(caracter) >= 97 and ord(caracter) <= 122) or (ord(caracter) == 32):#verifica si su valor entero entra en el rango solicitado
            bandera_caracter = True
        else:
            bandera_caracter = False
            break
    return bandera_caracter

'------------------------------------------------------------------------------------------------'
#EJERCICIO 1
def entrada_datos(legajos,ape_nom,generos,pp,sp,promedios):
    "ESTA FUNCION REALIZA EL INGRESO DE DATOS, UTILIZANDO FUNCIONES DE VALIDACIONES "
    #INGRESO DE LEGAJOS Y SU VALIDACION
    while True:
        legajo = input('Ingrese el numero de legajo: ')
        validacion_legajo = es_int(legajo)
        if validacion_legajo == True:
            legajo = int(legajo)
            if legajo not in legajos:
                legajos.append(legajo)
                break
            else:
                print('EL NUMERO DE LEGAJO YA SE ENCUENTRA INGRESADO')
        else:
            print('INGRESE UN VALOR NUMERICO')
    #INGRESO DE APELLIDO/NOMBRE Y SU VALIDACION
    while True:
        ape_nom_estudiante = input('Ingrese el apellido y nombre del estudiante: ')
        validacion_ape_nom = apellido_nombre(ape_nom_estudiante)
        if validacion_ape_nom == True:
            ape_nom.append(ape_nom_estudiante)
            break
        else:
            print('INGRESE UNA CADENA DE CARACTERES VALIDA')
    #INGRESO DE GENERO Y SU VALIDACION
    while True:
        genero = input('Ingrese el genero del estudiante M/F/X: ')
        validacion_genero = validar_genero(genero)
        if validacion_genero == True:
            generos.append(genero)
            break
        else:
            print('INGRESE UN GENERO VALIDO')
    #INGRESO DE PP Y SU VALIDACION
    while True:
        primer_parcial = input('Ingrese la nota del primer parcial: ')
        validacion_pp = nota_1_10(primer_parcial)
        if validacion_pp == True:
            primer_parcial = int(primer_parcial)
            pp.append(primer_parcial)
            break
        else:
            print('INGRESE UNA NOTA VALIDA')
    #INGRESO DE SP Y SU VALIDACION
    while True:
        segundo_parcial = input('Ingrese la nota del segundo parcial: ')
        validacion_sp = nota_1_10(segundo_parcial)
        if validacion_sp == True:
            segundo_parcial = int(segundo_parcial)
            sp.append(segundo_parcial)
            break
        else:
            print('INGRESE UNA NOTA VALIDA')
    promedios.append(0)
    
'------------------------------------------------------------------------------------------------'
#EJERCICIO 2
#MOSTRAR DATOS ESTUDIANTE
def mostrar_estudiante(legajos:list,ape_nom:list,generos:list,pp:list,sp:list,indice:int):
    "ESTA FUNCION MUESTRA UNO POR UNO LOS DATOS DEL ESTUDIANTE MEDIANTE LOS PARAMETROS LISTA Y INDICE"
    legajo = legajos[indice]
    nombre = ape_nom[indice]
    genero = generos[indice]
    primer_parcial = pp[indice]
    segundo_parcial = sp[indice]
    print(legajo,'/',nombre,'/',genero,'/',primer_parcial,'/',segundo_parcial)
#RECORRER Y MOSTRAR DATOS DEL ESTUDIANTE
def recorrer_y_mostrar(legajos:list,ape_nom:list,generos:list,pp:list,sp:list):
    "ESTA FUNCION RECORRE LAS LLAVES DEL DICCIONARIO MEDIANTE UN FOR Y MUESTRA LOS DATOS DEL ESTUDIANTE USANDO LA FUNCION MOSTRAR_ESTUDIANTE"
    cant_estudiantes = len(legajos)
    print('LEGAJOS/APELLIDO NOMBRE/GENERO/PP/SP')
    for x in range(cant_estudiantes):
        mostrar_estudiante(legajos,ape_nom,generos,pp,sp,x)
'------------------------------------------------------------------------------------------------'
#EJERCICIO 3
"ESTA FUNCION CALCULA LOS PROMEDIOS SUMANDO LOS VALORES PP Y SP DIVIENDOLOS EN 2"
def mostrar_promedios(legajos:list,ape_nom:list,generos:list,pp:list,sp:list,promedios:list):
    cant_elementos = len(legajos)
    for x in range(cant_elementos):
        promedio = (pp[x] + sp[x]) / 2
        promedios[x] = promedio
    print('LEGAJOS/APELLIDO NOMBRE/GENERO/PP/SP/PROMEDIOS')
    for i in range(cant_elementos):
        print(legajos[i],'/',ape_nom[i],'/',generos[i],'/',pp[i],'/',sp[i],'/',promedios[i])
'------------------------------------------------------------------------------------------------'
#EJERCICIO 4
"ESTA FUNCION MUESTRA LOS PROMEDIOS COMPARANDOLOS ENTRE SI, ORDENANDO LAS POSICIONES Y IMPRIMIENDOLAS DE MANERA DESCENDENTE"
def promedios_descendentes(legajos:list,ape_nom:list,generos:list,pp:list,sp:list,promedios:list):
    cant_elementos = len(legajos)
    indices_ordenados = list(range(cant_elementos))
    for x in range(cant_elementos):
        for j in range(0,cant_elementos -x -1):
            #RECORREMOS LA FUNCION COMPARANDO EL ELEMENTO CON SU SIGUIENTE, Y SI SU SIGUIENTE ES MAYOR, SE INVIERTEN LAS POSICIONES DE SUS INDICES
            if promedios[indices_ordenados[j]] < promedios[indices_ordenados[j+1]]:
                         indices_ordenados[j],indices_ordenados[j+1] = indices_ordenados[j+1],indices_ordenados[j]
    print('LEGAJOS/APELLIDO NOMBRE/GENERO/PP/SP/PROMEDIOS')
    for elemento in indices_ordenados:
        print(legajos[elemento],'/',ape_nom[elemento],'/',generos[elemento],'/',pp[elemento],'/',sp[elemento],'/',promedios[elemento])
'------------------------------------------------------------------------------------------------'
#EJERCICIO 5
def mostrar_mayor_promedio(legajos:list,ape_nom:list,generos:list,pp:list,sp:list,promedios:list):
    "ESTA FUNCION IMPRIME EL/LOS DATOS QUE TIENEN EL MAYOR PROMEDIO"
    cant_elementos = len(legajos)
    posiciones_mayores =[]
    mayor_promedio = 0
    for x in range(cant_elementos):
        #BUSCAMOS EL PROMEDIO MAS ALTO
        if promedios[x] > mayor_promedio:
            mayor_promedio = promedios[x]
    for i in range(cant_elementos):
        #BUSCAMOS SI HAY UNO O MAS ELEMENTOS CON ESE PROMEDIO Y GUARDAMOS SU POSICION
        if promedios[i] == mayor_promedio:
            posiciones_mayores.append(i)
    print('LEGAJOS/APELLIDO NOMBRE/GENERO/PP/SP/PROMEDIOS')
    for elemento in posiciones_mayores:
        print(legajos[elemento],'/',ape_nom[elemento],'/',generos[elemento],'/',pp[elemento],'/',sp[elemento],'/',promedios[elemento])
'------------------------------------------------------------------------------------------------'
#EJERCICIO 6
def buscar_legajo(legajos:list,ape_nom:list,generos:list,pp:list,sp:list,promedios:list):
    "ESTA FUNCION IMPRIME LOS DATOS DE UN LEGAJO ESPECIFICO BUSCADP"
    while True:
        lista_legajos = legajos
        legajo_buscado = input(f'Ingrese el legajo a buscar{lista_legajos}: ')
        validacion_legajo = es_int(legajo_buscado)
        if validacion_legajo == True:
            legajo_buscado = int(legajo_buscado)
            if legajo_buscado in lista_legajos:
                break
            else:
                print('EL LEGAJO NO SE ENCUENTRA EN LA LISTA')
        else:
            print('INGRESE SOLAMENTE CARACTERES NUMERICOS')
    for i in range(len(legajos)):
        #RECORREMOS LOS ELEMENTOS LISTA_LEGAJOS[I] CON UN FOR Y SI ES IGUAL AL LEGAJO BUSCADO GUARDAMOS LA POSICION PARA LUEGO IMPRIMIR LOS ELEMENTOS DE ESA POSICION
        if lista_legajos[i] == legajo_buscado:
            posicion = i
    print('LEGAJOS/APELLIDO NOMBRE/GENERO/PP/SP/PROMEDIOS')
    print(legajos[i],'/',ape_nom[i],'/',generos[i],'/',pp[i],'/',sp[i],'/',promedios[i])
                
        
                                                                                                    

