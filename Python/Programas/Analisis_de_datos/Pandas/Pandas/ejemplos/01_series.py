# Ejemplo 3.3.1: la Serie (una columna de datos con índice)

# Importamos pandas con el alias universal pd
import pandas as pd

# Lista normal de Python con 4 notas
grades_list = [8.5, 7.0, 9.2, 6.5]

# Serie a partir de la lista: Pandas pone el índice 0,1,2,3 automáticamente
grades_series = pd.Series(grades_list)
print("Serie con índice automático:")
print(grades_series)

# Etiquetas que usaremos como índice
subjects = ['Math', 'History', 'Physics', 'Literature']
# Serie con índice personalizado y con nombre (.name = cabecera de la columna)
grades_series_idx = pd.Series(grades_list, index=subjects, name='Notas')
print("\nSerie con índice de etiquetas:")
print(grades_series_idx)

# Acceso por etiqueta (más legible que por posición)
print("\nNota de Physics:", grades_series_idx['Physics'])

# --- Atributos principales ---
# Array de NumPy por debajo
print("\n.values:", grades_series_idx.values)
# Etiquetas del índice
print(".index:", list(grades_series_idx.index))
# Nombre de la Serie
print(".name:", grades_series_idx.name)
# Número de elementos
print(".size:", grades_series_idx.size)
# Tupla con la forma (n,)
print(".shape:", grades_series_idx.shape)
# Tipo de los valores
print(".dtype:", grades_series_idx.dtype)

# --- Aritmética vectorizada (sin bucles) ---
# Suma 1 a todas las notas a la vez
print("\nNotas + 1:")
print(grades_series_idx + 1)
# Multiplica todas las notas por 1.1
print("\nNotas * 1.1:")
print(grades_series_idx * 1.1)

# --- Estadísticas ---
# Media aritmética
print("\nMedia:", grades_series_idx.mean())
# Mediana (valor central)
print("Mediana:", grades_series_idx.median())
# Desviación estándar
print("Desviación estándar:", round(grades_series_idx.std(), 3))
# Máximo y mínimo
print("Máx / Mín:", grades_series_idx.max(), "/", grades_series_idx.min())
# Suma total
print("Suma:", grades_series_idx.sum())
# Número de valores NO nulos
print("Count:", grades_series_idx.count())

# Filtrado con máscara (igual que en NumPy): notas mayores que 7
print("\nNotas > 7:")
print(grades_series_idx[grades_series_idx > 7])
