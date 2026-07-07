from biblioteca import *
legajos = []
ape_nom = []
generos = []
pp = []
sp = []
promedios = []
def inicio():
    print('--------------------------------------------------------------------------------------')
    print('SISTEMA DE DATOS ESTUDIANTILES')
    print('--------------------------------------------------------------------------------------')
    print('[1] PARA REALIZAR LA CARGA DE DATOS SECUENCIAL')
    print('[2] PARA MOSTRAR TODOS LOS DATOS DE LOS ESTUDIANTES')
    print('[3] PARA CALCULAR PROMEDIO DE CADA ESTUDIANTE')
    print('[4] PARA MOSTRAR LISTA DE ESTUDIANTES ORDENADO POR PROMEDIO DE MANERA DESCENDENTE')
    print('[5] PARA MOSTRAR EL/LOS ESTUDIANTES CON MAYOR PROMEDIO')
    print('[6] PARA BUSCAR INFORMACION DE UN ESTUDIANTE POR LEGAJO')
    print('[7] PARA SALIR DEL PROGRAMA')
    print('--------------------------------------------------------------------------------------')
#VALIDACION ENTRADA
    while True:
        entrada = input('Ingrese opcion a elegir: ')
        validacion_entrada = es_int(entrada)
        if validacion_entrada == True:
            entrada = int(entrada)
            if 1 <= entrada <= 10:
                break
            else:
                print('LA OPCION ELEGIDA DEBE SER DEL 1 AL 10')
        else:
            print('DEBE INGRESAR UN VALOR NUMERICO')
            
    match entrada:
        case 1:
            entrada_datos(legajos,ape_nom,generos,pp,sp,promedios)
            inicio()
        case 2:
            if len(legajos) == 0:
                print('LAS LISTAS ESTAN VACIAS')
                inicio()
            else:
                recorrer_y_mostrar(legajos,ape_nom,generos,pp,sp)
                inicio()  
        case 3:
            if len(legajos) == 0:
                print('LAS LISTAS ESTAN VACIAS')
                inicio()
            else:
                mostrar_promedios(legajos,ape_nom,generos,pp,sp,promedios)
                inicio()
        case 4:
            if len(legajos) == 0:
                print('LAS LISTAS ESTAN VACIAS')
                inicio()
            else:
                promedios_descendentes(legajos,ape_nom,generos,pp,sp,promedios)
                inicio()
        case 5:
            if len(legajos) == 0:
                print('LAS LISTAS ESTAN VACIAS')
                inicio()
            else:
                mostrar_mayor_promedio(legajos,ape_nom,generos,pp,sp,promedios)
                inicio()
        case 6:
            if len(legajos) == 0:
                print('LAS LISTAS ESTAN VACIAS')
                inicio()
            else:
                buscar_legajo(legajos,ape_nom,generos,pp,sp,promedios)
                inicio()
     
        case 7:
            return('HASTA LUEGO')
inicio()
           
