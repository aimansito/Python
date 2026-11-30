# Ejercicio 1: procedimiento EscribirCentrado (texto centrado y subrayado con =)


# Definimos el procedimiento que recibe el texto a escribir
def escribir_centrado(texto):
    espacios = 40 - len(texto) // 2
    print(" " * espacios + texto)
    print(" " * espacios + "=" * len(texto))


mensaje = input("Introduce un texto: ")
escribir_centrado(mensaje)
