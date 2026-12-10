# Ejemplo 3.7 y 3.8: ordenación y agregaciones con groupby (dataset Titanic)

# Importamos pandas
import pandas as pd

# Ver todas las columnas al imprimir
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 200)

# --- Ordenación ---
df_customers = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Carol', 'David'],
    'Age': [28, 34, 25, 45],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston'],
    'Income': [32000, 45000, 28000, 52000]
})
# Ascendente (por defecto)
print("Por edad ascendente:")
print(df_customers.sort_values('Age'))
# Descendente
print("\nPor ingresos descendente:")
print(df_customers.sort_values('Income', ascending=False))
# Ordenar y reiniciar el índice a 0,1,2...
print("\nOrdenado con reset_index(drop=True):")
print(df_customers.sort_values('Age').reset_index(drop=True))

# --- Cargamos el Titanic ---
BASE = 'https://raw.githubusercontent.com/jgarcia314/'
url_titanic = BASE + 'analisis-datos-python-fp/main/data/raw/titanic.csv'
df_titanic = pd.read_csv(url_titanic)

# --- Agregación simple ---
# Edad media por clase
print("\nEdad media por clase:")
print(df_titanic.groupby('Pclass')['Age'].mean().round(2))
# Número de pasajeros por clase
print("\nPasajeros por clase (size):")
print(df_titanic.groupby('Pclass').size())
# Varias estadísticas a la vez
print("\nEdad por sexo (mean, min, max):")
print(df_titanic.groupby('Sex')['Age'].agg(['mean', 'min', 'max']).round(2))
# Agrupar por dos columnas: supervivencia por clase y sexo
print("\nSupervivencia por clase y sexo:")
print(df_titanic.groupby(['Pclass', 'Sex'])['Survived'].mean().round(2))

# --- Agregaciones múltiples con diccionario ---
print("\nagg con diccionario:")
print(df_titanic.groupby('Pclass').agg({
    'Age': ['mean', 'std'],
    'Fare': ['mean', 'max'],
    'Survived': 'mean'
}).round(2))

# Función propia: rango (máx - mín)
def range_func(serie):
    # Devuelve la diferencia entre el máximo y el mínimo
    return serie.max() - serie.min()

print("\nRango de edad por clase (función propia):")
print(df_titanic.groupby('Pclass')['Age'].agg(range_func))

# --- transform: un valor por FILA ---
class_mean = df_titanic.groupby('Pclass')['Age'].transform('mean')
print("\nagg devuelve", df_titanic.groupby('Pclass')['Age'].agg('mean').shape[0], "filas;",
      "transform devuelve", class_mean.shape[0], "filas")
# Edad de cada pasajero respecto a la media de su clase
df_titanic['Age_relative'] = df_titanic['Age'] - class_mean
print(df_titanic[['Name', 'Pclass', 'Age', 'Age_relative']].head().round(2))
