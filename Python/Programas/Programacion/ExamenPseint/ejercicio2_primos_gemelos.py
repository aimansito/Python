# Ejercicio 2: Primos gemelos (traducido de Ejercicio2_PrimosGemelos.psc)
# Dos números son primos gemelos si los dos son primos y se diferencian en 2

# Importamos math para usar la raíz cuadrada
import math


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


# Devuelve True si el número es primo
def es_primo(num):
    # Empezamos a probar divisores desde el 2
    contador = 2
    # Basta con probar hasta la raíz cuadrada (int() quita los decimales, como Trunc)
    limite = int(math.sqrt(num))
    # Suponemos que es primo
    primo = True
    # Mientras queden divisores por probar y siga siendo primo
    while contador <= limite and primo:
        # Si la división es exacta, tiene un divisor y no es primo
        if num % contador == 0:
            # Marcamos que no es primo
            primo = False
        # Pasamos al siguiente divisor
        contador += 1
    # Devolvemos el resultado
    return primo


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------

# Pedimos el primer número (mayor o igual que 2)
num1 = pedir_numero("Introduce el número 1: ", 2)
# Pedimos el segundo número (mayor o igual que 2)
num2 = pedir_numero("Introduce el número 2: ", 2)

# Son gemelos si los dos son primos y la diferencia (sin signo) es 2
if es_primo(num1) and es_primo(num2) and abs(num1 - num2) == 2:
    # Lo indicamos
    print(f"Los números {num1} y {num2} son PRIMOS GEMELOS")
# Si no se cumple alguna condición
else:
    # Indicamos que no lo son
    print("No son primos gemelos")
