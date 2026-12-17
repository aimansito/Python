n = int(input().strip())

s_total = 0
m_total = 0
l_total = 0

for i in range(n):
    parte = input().strip().split()
    tamano = parte[0]
    porciones = int(parte[1])
    
    if tamano == "S":
        s_total = s_total + porciones
    elif tamano  == "M":
        m_total = m_total + porciones
    elif tamano == "L":
        l_total == l_total + porciones

cajas_s = (s_total + 5) 
cajas_m = (m_total + 7) 
cajas_l = (l_total + 11) 

print(cajas_s + cajas_m + cajas_l)