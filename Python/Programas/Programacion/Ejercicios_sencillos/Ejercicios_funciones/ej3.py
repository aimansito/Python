# Ejercicio 3: función que calcula la temperatura media de un día


# Función que recibe la máxima y la mínima y devuelve la media
def temperatura_media(maxima, minima):
    return (maxima + minima) / 2


# Pedimos cuántos días vamos a introducir
dias = int(input("¿Cuántos días vas a introducir? "))
for i in range(1, dias + 1):
    maxima = float(input(f"Día {i} - temperatura máxima: "))
    minima = float(input(f"Día {i} - temperatura mínima: "))
    print(f"Temperatura media del día {i}: {temperatura_media(maxima, minima):.1f}")
