n = int(input())


if n > 1 and n < 1000000: 
    binario = bin(n)[2:]
    solucion = int(str(binario)[::-1])
    solucion2 = int(solucion,2)

print(binario)
print(solucion2)