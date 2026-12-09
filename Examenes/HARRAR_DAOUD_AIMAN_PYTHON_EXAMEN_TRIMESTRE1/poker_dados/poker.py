import math 
import Random

def tirada_dados(lista_dados: list[int]) -> int:
    enteros = -1
    aux =  int[5]

    if len(lista_dados) == 5:
        for i in range(len(lista_datos)):
            if lista_dados[i] >= 1 or lista_dados[i] <= 6:
                    if(lista_dados[i] == 1):
                        aux[0] +=  1
                    elif (lista_dados[i] == 2):
                        aux[1] += 1
                    elif (lista_dados[i] == 3):
                        aux[2] += 1
                    elif (lista_dados[i] == 4):
                        aux[3] += 1
                    elif (lista_dados[i] == 5):
                        aux[4] += 1
                    else:
                        aux[5] += 1
    else:
        return enteros

    for j in range(len(aux)):
        if(aux[j] == 0):
            enteros = 0
        elif(aux[j] == 2):
            enteros = 2
        elif(aux[j] == 2):
            enteros = 3
        elif(aux[j] == 2):
            enteros = 4
        elif(aux[j] == 2):
            enteros = 5
        elif(aux[j] == 2):
            enteros = 6
        else:
            enteros = -1
    return enteros 
    

print("PROGRAMA PRINCIPAL")

nombre1 = input("Introduce tu nombre")
while nombre1.isdigit():

    TypeError("Introduce un nombre con caracter")
    nombre1 = input("Escribe un  nombre")

nombre2 = input("Introduce tu nombre")
while nombre2.isdigit():

    TypeError("Introduce un nombre con caracter")
    nombre2 = input("Escribe un  nombre")

numRondas = input("Introduce el número de rondas")
while not numRondas.isdigit() or (numRondas < 5 and numRondas > 10):
    ValueError ("Introduce un número en el rango establecido")
    TypeError ("Introduce un numero")


lista1 = [5]
lista2 = [5]
while numRondas == 0:
    for i in range(len(lista1)):
        lista1[i] = Random.randInt(1,5)

    for j in range(len(lista2)):
        lista2[j] = Random.randInt(1,5)

    

