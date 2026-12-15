casos = int(input().strip())

for i in range(casos):
    a,b,c = map(int, input().strip().split())
    
    if (
        a + b == c
        or a - b == c
        or b - a == c
        or a * b == c
        or (b != 0 and a == c * b)
        or (a != 0 and b == c * a)
    ):
        print("Posible")
    else:
        print("Imposible")