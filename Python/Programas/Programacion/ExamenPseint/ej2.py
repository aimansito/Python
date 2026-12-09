import math


def pedir_numero(mensaje,minimo):
    texto = input(mensaje).strip()
    while not texto.isdigit() or int(texto) < minimo:
        print(f"Valor no válido. Debe ser un número mayor o igual que {minimo}")
        texto = input(mensaje).strip()
    return int(texto)

def es_primo(num):
    contador = 2
    limite = int(math.sqrt(num))
    primo = True
    while contador <= limite and primo: 
        if num % contador == 0:
            primo = False

        contador += 1 
    return primo


num1 = pedir_numero("Introduce el num 1: ", 2)
num2 = pedir_numero("Introduce el num 2: ", 2)

if es_primo(num1) and es_primo(num2) and abs(num1-num2) == 2:
    print(f"Los numeros {num1} y {num2} son PRIMOS GEMELOS")

else: 
    print("No son primos gemelos")