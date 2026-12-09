import random
INTENTOS = 7

def pedir_numero(mensaje, minimo,maximo):
    texto = input(mensaje).strip()
    while not texto.isdigit() or int(texto) < minimo or int(texto) > maximo:
        print(f"Valor no valido.Debe ser un numero entre {maximo} y {minimo}")
        texto = input(mensaje).strip()

    return int(texto)


acierto = False
num_secreto = random.randint(1,100)
i = 0
while not acertado and i < INTENTOS:
    i += 1
    num_usuario = pedir_numero(f"Intento {i} de {INTENTOS}. Introduce un número: ", 1, 100)
    if num_usuario > num_secreto:
        print("El número secreto es MENOR")
    elif num_usuario < num_secreto:
        print("El número secreto es MAYOR")
    else: 
        acertado = True
        print(f"Has acertado en {i} intentos")

if not acertado:
    print("El número secreto es: ", num_secreto)