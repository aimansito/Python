# Ejercicio 1: Cifrado César (traducido de Ejercicio1_CifradoCesar.psc)

# Alfabeto que se usa para cifrar (solo letras minúsculas, sin ñ)
ALFABETO = "abcdefghijklmnopqrstuvwxyz"


# Pide un número entero entre minimo y maximo y lo repite hasta que sea correcto
def pedir_numero(mensaje, minimo, maximo):
    # Leemos lo que escribe el usuario quitando espacios de los lados
    texto = input(mensaje).strip()
    # Repetimos mientras no sea un número o esté fuera del rango
    while not texto.isdigit() or int(texto) < minimo or int(texto) > maximo:
        # Avisamos del error
        print(f"Valor no válido. Debe ser un número entre {minimo} y {maximo}.")
        # Volvemos a pedirlo
        texto = input(mensaje).strip()
    # Devolvemos el número ya convertido a entero
    return int(texto)


# Devuelve la letra del alfabeto que está en la posición indicada
def caracter_alfabeto(posicion):
    # Con % volvemos al principio si nos pasamos de la "z" (posición 26 -> "a")
    return ALFABETO[posicion % len(ALFABETO)]


# Devuelve la posición de una letra en el alfabeto, o -1 si no está
def buscar_caracter_alfabeto(car):
    # Suponemos que no está
    posicion = -1
    # Recorremos las 26 posiciones del alfabeto
    for i in range(26):
        # Si la letra de esta posición es la que buscamos
        if car == caracter_alfabeto(i):
            # Guardamos la posición
            posicion = i
    # Devolvemos la posición encontrada (o -1)
    return posicion


# Cifra el mensaje desplazando cada letra n posiciones
def cifrar(mensaje, n):
    # Cadena vacía donde construimos el mensaje cifrado
    cadena_cifrada = ""
    # Recorremos el mensaje carácter a carácter
    for car in mensaje:
        # Buscamos la posición del carácter en el alfabeto
        posicion = buscar_caracter_alfabeto(car)
        # Si no está en el alfabeto (espacio, número, signo...)
        if posicion < 0:
            # Lo dejamos igual
            cadena_cifrada += car
        # Si es una letra del alfabeto
        else:
            # Añadimos la letra que está n posiciones más adelante
            cadena_cifrada += caracter_alfabeto(posicion + n)
    # Devolvemos el mensaje cifrado
    return cadena_cifrada


# Descifra el mensaje: desplazar 26-n hacia delante es lo mismo que n hacia atrás
def descifrar(mensaje, n):
    # Reutilizamos la función cifrar
    return cifrar(mensaje, 26 - n)


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------

# Mensaje de bienvenida
print("Bienvenido al programa Cifrado César")
# Opción elegida (empieza en 0 para entrar en el bucle)
opcion = 0
# Repetimos hasta que se elija la opción 3 (salir)
while opcion != 3:
    # Pedimos el mensaje
    mensaje = input("Introduzca el mensaje a cifrar/descifrar: ")
    # Pedimos la clave entre 1 y 25
    n = pedir_numero("Introduzca el valor de la clave [1-25]: ", 1, 25)
    # Pedimos la opción entre 1 y 3
    opcion = pedir_numero("Introduzca la opción deseada (1-cifrar, 2-descifrar, 3-salir): ", 1, 3)
    # Opción 1: cifrar
    if opcion == 1:
        # Mostramos el mensaje cifrado
        print("El mensaje cifrado es:", cifrar(mensaje, n))
    # Opción 2: descifrar
    elif opcion == 2:
        # Mostramos el mensaje descifrado
        print("El mensaje descifrado es:", descifrar(mensaje, n))
