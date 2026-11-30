# Ejercicio 5: Número equilibrado (traducido de Ejercicio5_NumeroEquilibrado.psc)
# Un número es equilibrado si la suma de sus cifras pares es igual
# a la suma de sus cifras impares. Ejemplo: 1236 -> pares 2+6=8, impares 1+3=4 -> NO


# Pide un número entero mayor o igual que minimo y lo repite hasta que sea correcto
def pedir_numero(mensaje, minimo):
    # Leemos lo que escribe el usuario quitando espacios de los lados
    texto = input(mensaje).strip()
    # Repetimos mientras no sea un número o sea menor que el mínimo
    while not texto.isdigit() or int(texto) < minimo:
        # Avisamos del error
        print(f"Valor no válido. Debe ser un número mayor o igual que {minimo}.")
        # Volvemos a pedirlo
        texto = input(mensaje).strip()
    # Devolvemos el número ya convertido a entero
    return int(texto)


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------

# Suma de las cifras pares
suma_pares = 0
# Suma de las cifras impares
suma_impares = 0

# Pedimos el número (mayor o igual que 1)
numero_introducido = pedir_numero("Introduzca un número mayor o igual que 1: ", 1)

# Copiamos el número para ir quitándole cifras sin perder el original
num = numero_introducido
# Repetimos mientras queden cifras
while num > 0:
    # La última cifra es el resto de dividir entre 10
    digito = num % 10
    # Quitamos la última cifra con la división entera
    num = num // 10
    # Si la cifra es par
    if digito % 2 == 0:
        # La sumamos a las pares
        suma_pares += digito
    # Si es impar
    else:
        # La sumamos a las impares
        suma_impares += digito

# Si las dos sumas son iguales
if suma_pares == suma_impares:
    # Es equilibrado
    print(f"El número {numero_introducido} es equilibrado")
# Si no
else:
    # No es equilibrado
    print(f"El número {numero_introducido} NO es equilibrado")
