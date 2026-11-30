# Ejercicio 6: Notas aleatorias de 10 alumnos y cuántas hay de cada calificación
# (traducido de Ejercicio6_NotasAlumnado.psc)

# Importamos random para generar las notas
import random

# Número de alumnos
NUM_ALUMNOS = 10

# Nombre de cada calificación (misma posición que en cantidad_notas)
calificaciones = ["Suspensos", "Aprobados", "Notables", "Sobresalientes"]
# Contador de notas de cada calificación, todos empiezan en 0
cantidad_notas = [0, 0, 0, 0]

# Lista donde guardamos la nota de cada alumno
notas_alumnos = []
# Generamos las notas aleatorias de 0 a 10
for i in range(NUM_ALUMNOS):
    # Añadimos una nota aleatoria a la lista
    notas_alumnos.append(random.randint(0, 10))

# Contamos las notas de cada calificación
for i in range(NUM_ALUMNOS):
    # Mostramos la nota del alumno (i + 1 para empezar a contar en 1)
    print(f"Nota del alumno/a {i + 1}: {notas_alumnos[i]}")
    # De 0 a 4: suspenso
    if notas_alumnos[i] <= 4:
        # Sumamos un suspenso
        cantidad_notas[0] += 1
    # 5 o 6: aprobado
    elif notas_alumnos[i] <= 6:
        # Sumamos un aprobado
        cantidad_notas[1] += 1
    # 7 u 8: notable
    elif notas_alumnos[i] <= 8:
        # Sumamos un notable
        cantidad_notas[2] += 1
    # 9 o 10: sobresaliente
    else:
        # Sumamos un sobresaliente
        cantidad_notas[3] += 1

# Mostramos la cantidad de notas de cada calificación
for i in range(4):
    # Por ejemplo: "Hay 3 Aprobados"
    print(f"Hay {cantidad_notas[i]} {calificaciones[i]}")
