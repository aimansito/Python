def cuadrado_sumando(n: int)-> int:
    aux = 0
    num = 1
    numPotencia = (n*n)

    while num < numPotencia:
        if((numPotencia - 1)==num):
            num = num + 1
        else:
            num = num + 2
    return num 



num = input("Introduce un numero")
while not num.isdigit():

    TypeError("No es numero")
    input("Introduce un numero")

print(cuadrado_sumando(num))

