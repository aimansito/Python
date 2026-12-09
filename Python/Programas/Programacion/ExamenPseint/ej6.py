import random 

NUM_ALUMNOS = 10


calificaciones = ["Suspensos", "Aprobados", "Notables", "Sobresalientes"]
cantidad_notas = [0,0,0,0]
notas_alumnos=[]

for i in range(NUM_ALUMNOS):
    notas_alumnos.append(random.randint(0,10))


for i in range(NUM_ALUMNOS):
    print(f"Nota del alumno/a {i+1}: {notas_alumnos[i]}")
    if notas_alumnos[i] <= 4:
        cantidad_notas[0] += 1
    elif notas_alumnos[i] <= 6:
        cantidad_notas[1] += 1
    elif notas_alumnos[i] <= 8:
        cantidad_notas[2] += 1
    else:
        cantidad_notas[3] += 1

for i in range(4): 
    print(f"Hay {cantidad_notas[i]} {calificaciones[i]}")