# Ejercicio 4: Temperaturas de la semana y días que superan la media
# (traducido de Ejercicio4_Temperatura.psc)

# Temperatura mínima permitida
TEMP_MINIMA = -50
# Temperatura máxima permitida
TEMP_MAXIMA = 60


# Devuelve True si el texto es un número real (puede llevar "-" delante y un ".")
def es_numero_real(texto):
    # Si empieza por "-", lo quitamos para revisar el resto
    if texto.startswith("-"):
        # Nos quedamos con todo menos el primer carácter
        texto = texto[1:]
    # Quitamos el primer punto decimal (solo uno: 2.5 vale, 2.5.1 no)
    texto = texto.replace(".", "", 1)
    # Lo que queda tienen que ser solo dígitos
    return texto.isdigit()


# Pide una temperatura entre TEMP_MINIMA y TEMP_MAXIMA y la repite hasta que sea correcta
def pedir_temperatura(mensaje):
    # Leemos lo que escribe el usuario quitando espacios de los lados
    texto = input(mensaje).strip()
    # Repetimos mientras no sea un número o esté fuera del rango
    while not es_numero_real(texto) or float(texto) < TEMP_MINIMA or float(texto) > TEMP_MAXIMA:
        # Avisamos del error
        print(f"Valor no válido. Debe ser un número entre {TEMP_MINIMA} y {TEMP_MAXIMA}.")
        # Volvemos a pedirla
        texto = input(mensaje).strip()
    # Devolvemos la temperatura convertida a número real
    return float(texto)


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------

# Lista con los nombres de los días
dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
# Lista donde guardamos la temperatura de cada día
temperaturas = []

# Acumulador para la suma de temperaturas
suma = 0
# Leemos la temperatura de cada día
for i in range(7):
    # Pedimos la temperatura validando el rango
    temperatura = pedir_temperatura(f"Introduce la temperatura del día {i + 1}: ")
    # La guardamos en la lista
    temperaturas.append(temperatura)
    # La sumamos al total
    suma += temperatura

# Contador de días que superan la media
dias_superan_media = 0
# Calculamos la media
media = suma / 7
# Mostramos la media con 2 decimales
print(f"La temperatura media ha sido {media:.2f}ºC")
# Recorremos los 7 días
for i in range(7):
    # Si la temperatura del día supera la media
    if temperaturas[i] > media:
        # Mostramos el día
        print(f"El día {dias[i]} ha superado la media")
        # Contamos un día más
        dias_superan_media += 1
# Si ningún día ha superado la media
if dias_superan_media == 0:
    # Lo indicamos
    print("Ningún día de la semana supera la media")
