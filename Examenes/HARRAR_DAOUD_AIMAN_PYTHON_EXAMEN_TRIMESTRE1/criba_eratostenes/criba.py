def criba_eratostenes(n: int) -> list[bool]:
    comprobado =[]
    
    for i in range(n):
        if i == 1 or i == 0:
            comprobado[i] = False
        else:
            comprobado[i] = True
        
        
    for j in range(n):
        if(comprobado[i] == True):
            comprobado[i * i]=False


def n_primos_eratostenes(criba: list[bool]) -> list[int]:
        verdadero = []
        for i in range(len(criba)):
            for j in range(len(verdadero)):
                if(criba[i]==True):
                    verdadero[j]=i
