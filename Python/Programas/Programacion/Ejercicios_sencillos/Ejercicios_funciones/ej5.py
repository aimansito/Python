# Ejercicio 5: función calcularMaxMin que devuelve el máximo y el mínimo de un arreglo


# Función que recibe una lista de números y devuelve (máximo, mínimo)
def calcular_max_min(numeros):
    # Suponemos que el primero es a la vez el máximo
    maximo = numeros[0]
    # Y también el mínimo
    minimo = numeros[0]
    for n in numeros:
        # Si encontramos uno mayor que el máximo actual
        if n > maximo:
            maximo = n
        # Si encontramos uno menor que el mínimo actual
        if n < minimo:
            minimo = n
    return maximo, minimo


cantidad = int(input("¿Cuántos números vas a introducir? "))
while cantidad < 1:
    cantidad = int(input("Debe ser al menos 1. ¿Cuántos números? "))
lista = []
for i in range(cantidad):
    lista.append(float(input(f"Número {i + 1}: ")))

maximo, minimo = calcular_max_min(lista)
print("Máximo:", maximo)
print("Mínimo:", minimo)


