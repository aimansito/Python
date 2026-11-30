# Ejercicio 3: Adivinar un número del 1 al 100 en 7 intentos
# (traducido de Ejercicio3_AdivinarNumero.psc)

# Importamos random para generar el número secreto
import random

# Número máximo de intentos
INTENTOS = 7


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


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------

# Indica si el jugador ha acertado
acertado = False
# Generamos el número secreto entre 1 y 100
num_secreto = random.randint(1, 100)

# Línea de depuración para conocer el número secreto en las pruebas
# print("Número secreto:", num_secreto)

# Número del intento actual
i = 0
# Repetimos hasta acertar o agotar los intentos
while not acertado and i < INTENTOS:
    # Pasamos al siguiente intento
    i += 1
    # Mostramos en qué intento estamos y pedimos el número
    num_usuario = pedir_numero(f"Intento {i} de {INTENTOS}. Introduce un número (1-100): ", 1, 100)
    # Si el número del usuario es mayor que el secreto
    if num_usuario > num_secreto:
        # El secreto es menor
        print("El número secreto es MENOR")
    # Si el número del usuario es menor que el secreto
    elif num_usuario < num_secreto:
        # El secreto es mayor
        print("El número secreto es MAYOR")
    # Si no es ni mayor ni menor, es igual
    else:
        # Marcamos que ha acertado
        acertado = True
        # Indicamos en cuántos intentos
        print(f"Has acertado en {i} intentos")

# Si al terminar no ha acertado
if not acertado:
    # Mostramos el número secreto
    print("El número secreto es:", num_secreto)
