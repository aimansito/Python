n = int(input().strip())
temperaturas = list(map(int, input().strip().split()))

contador = 0
for t in temperaturas:
    if t < 0:
        contador = contador + 1

print(contador)