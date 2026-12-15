movimientos = input().strip()
posicion_bola = 1

for movimiento in movimientos:
    if movimiento == "A":
        if posicion_bola == 1:
            posicion_bola = 2
        elif posicion_bola == 2:
            posicion_bola = 1
    elif movimiento == "B":
        if posicion_bola == 2:
            posicion_bola = 3
        elif posicion_bola == 3:
            posicion_bola = 2
    elif movimiento == "C":
        if posicion_bola == 1:
            posicion_bola = 3
        elif posicion_bola == 3:
            posicion_bola = 1

print(posicion_bola)