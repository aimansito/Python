ALFABETO = "abcdefghijklmnopqrstuvwxyz"

def pedirNumero(mensaje, minimo, maximo):
    texto = input(mensaje).strip()
    while not texto.isdigit() or int(texto) < minimo or int(texto) > maximo:
        print(f"Valor no válido. Debe ser un numero entero {minimo} y {maximo}")
        texto = input(mensaje).strip()
    return int(texto)


def caracterAlfabeto(posicion):
    return ALFABETO[posicion % len(ALFABETO)]


def buscarCaracterAlfabeto(car):
    posicion = -1 
    for i in range(26):
        if car == caracterAlfabeto(i):
            posicion = i
    return posicion

def cifrar(mensaje, n):
    cadena_cifrada = ""
    for car in mensaje:
        posicion = buscarCaracterAlfabeto(car)
        if posicion < 0:
            cadena_cifrada += car
        else:
            cadena_cifrada += caracterAlfabeto(posicion+n)
    return cadena_cifrada


def descifrar(mensaje, n):
    return cifrar(mensaje, 26-n)


print("Bienvenido al programa Cifrado Cesar")
opcion = 0
while opcion !=3:
    mensaje = input("Introduzca el mensaje a cifrar/descifrar: ")
    n = pedirNumero("Introduzca el valor de la clave[1-25]: ", 1, 25)
    opcion = pedirNumero("Introduzca la opción deseada(1-cifrar,2-descifrar,3-salir): ",1,3)
    if opcion == 1:
        print("El mensaje cifrado es: ",cifrar(mensaje,n))
    elif opcion == 2:
        print("El mensaje descifrado es: ",descifrar(mensaje,n))