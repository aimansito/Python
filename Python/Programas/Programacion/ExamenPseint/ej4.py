TEMP_MINIMA = -50
TEMP_MAXIMA = 60


def es_numero_real(texto):
    if texto.startswith("-"):
        texto = texto[1:]
    texto = texto.replace(".","",1)
    return texto.isdigit()

def pedir_temperatura(mensaje):
    texto = input(mensaje).strip()
    while not es_numero_real(texto) or float(texto) < TEMP_MINIMA or float(texto) > TEMP_MAXIMA:
        print(f"Valor no válido. Debe ser un número entre {TEMP_MINIMA} y {TEMP_MAXIMA}.")
        texto = input(mensaje).strip()
    return float(texto)


dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
temperaturas = []
suma = 0

for i in range(7):
    temperatura = pedir_temperatura(f"Introduce la temperatura del dia{i+1}: ")
    temperatura.append(temperatura)
    suma += temperatura

dias_superan_media = 0
media = suma/7
print(f"La temperatura media ha sido {media:.2f}ºC")

for i in range(7):
    if temperaturas[i] > media:
        print(f"El dia {dias[i]} ha superado la media")
        dias_superan_media += 1

if dias_superan_media == 0:
    print("Ningún dia de la semana supera la media")