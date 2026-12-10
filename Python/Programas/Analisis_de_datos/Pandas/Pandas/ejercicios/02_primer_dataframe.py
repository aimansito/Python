# Manos a la Obra (3.3.2): creando tu primer DataFrame (catálogo de streaming)
# Criterio: Puntuacion float, Año int, al menos una columna numérica y una de texto

# Importamos pandas
import pandas as pd

# 1. Diccionario con los datos de 5 películas
peliculas = {
    "Titulo": ["Origen", "El Padrino", "Interstellar", "Parásitos", "Coco"],
    # enteros -> int64
    "Año": [2010, 1972, 2014, 2019, 2017],
    "Director": ["Christopher Nolan", "Francis Ford Coppola",
                 "Christopher Nolan", "Bong Joon-ho", "Lee Unkrich"],
    # decimales -> float64
    "Puntuacion": [8.8, 9.2, 8.7, 8.5, 8.4],
    "Genero": ["Ciencia ficción", "Drama", "Ciencia ficción", "Thriller", "Animación"],
}

# 2. Convertimos el diccionario en DataFrame
df_peliculas = pd.DataFrame(peliculas)

# 3. Ritual HID completo
print("=== HEAD ===")
print(df_peliculas.head())

print("\n=== INFO ===")
# info() ya imprime; ¡con paréntesis!
df_peliculas.info()

print("\n=== DESCRIBE ===")
print(df_peliculas.describe())

# Interpretación de info(): ¿hay nulos? ¿tipos correctos?
print("\nNulos totales:", df_peliculas.isnull().sum().sum())
print("Tipo de Año:", df_peliculas['Año'].dtype, "| Tipo de Puntuacion:", df_peliculas['Puntuacion'].dtype)

# 4. Dimensiones: shape es un atributo, SIN paréntesis
print("\nDimensiones (filas, columnas):", df_peliculas.shape)
