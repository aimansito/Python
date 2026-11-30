# Ejercicio 4: función ConvertirEspaciado (un espacio tras cada letra)


# Función que recibe un texto y devuelve otro con un espacio tras cada carácter
def convertir_espaciado(texto):
    resultado = ""
    for caracter in texto:
        # Si el carácter es un espacio, lo saltamos para no duplicar espacios
        if caracter == " ":
            continue
        # Añadimos el carácter seguido de un espacio
        resultado = resultado + caracter + " "
    return resultado


texto = input("Introduce un texto: ")
print(f'"{convertir_espaciado(texto)}"')
