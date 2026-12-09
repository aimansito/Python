def pedir_numero(mensaje,minimo):
    texto = input(mensaje).strip()

    while not texto.isdigit() or int(texto) < minimo:
        print(f"Valor no válido. Debe ser un número mayor o igual que {minimo}")
        texto = input(mensaje).strip()

    return int(texto)


suma_pares = 0
suma_impares = 0

numero_introducido = pedir_numero("Introduzca un número mayor o igual que 1: ", 1)
num = numero_introducido


while num > 0:
    digito = num % 10
    num = num // 10
    if digito % 2 == 0:
        suma_pares += digito
    else: 
        suma_impares += digito


if suma_pares == suma_impares:
    print(f"El numero{numero_introducido} es equilibrado")
else:
    print(f"El numero {numero_introducido} NO es equilibrado")