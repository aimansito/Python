# Ejemplo 3.9: valores faltantes (NaN) y duplicados con el Titanic

# Importamos pandas
import pandas as pd

# Cargamos el Titanic
BASE = 'https://raw.githubusercontent.com/jgarcia314/'
url_titanic = BASE + 'analisis-datos-python-fp/main/data/raw/titanic.csv'
df_titanic = pd.read_csv(url_titanic)

# --- Diagnóstico ---
# Nulos por columna
print("Nulos por columna:")
print(df_titanic.isnull().sum())
# Porcentaje de nulos por columna, solo las que tienen alguno
porcentaje = (df_titanic.isnull().sum() / len(df_titanic)) * 100
print("\n% de nulos:")
print(porcentaje[porcentaje > 0].round(1))
# Primeras 3 filas con Age nula
print("\nFilas con Age nula:")
print(df_titanic[df_titanic['Age'].isnull()][['Name', 'Age']].head(3))
# Total de nulos en todo el DataFrame
print("\nTotal de nulos:", df_titanic.isnull().sum().sum())

# --- Eliminar ---
# Filas con CUALQUIER nulo (se pierden muchísimas)
print("\ndropna() ->", df_titanic.dropna().shape)
# Solo filas con Age nula
print("dropna(subset=['Age']) ->", df_titanic.dropna(subset=['Age']).shape)
# Columnas con menos de 500 valores no nulos (cae Cabin)
print("dropna(axis=1, thresh=500) ->", df_titanic.dropna(axis=1, thresh=500).shape)

# --- Imputar (siempre sobre una COPIA) ---
df_imputed = df_titanic.copy()
# Constante para la categórica Cabin
df_imputed['Cabin'] = df_imputed['Cabin'].fillna('Unknown')
# Mediana para la numérica Age
age_median = df_titanic['Age'].median()
df_imputed['Age'] = df_imputed['Age'].fillna(age_median)
# Moda para la categórica Embarked; mode() devuelve una Serie, por eso [0]
embarked_mode = df_titanic['Embarked'].mode()[0]
df_imputed['Embarked'] = df_imputed['Embarked'].fillna(embarked_mode)
print(f"\nMediana de Age: {age_median} | Moda de Embarked: {embarked_mode}")
print("Nulos tras imputar:", df_imputed.isnull().sum().sum())

# --- Imputación por grupo: mediana de edad según la clase ---
print("\nMediana de Age por clase:")
print(df_titanic.groupby('Pclass')['Age'].median())

# --- ffill: rellena con el valor anterior (series temporales) ---
temperaturas = pd.Series([20.0, None, None, 23.0, None])
print("\nffill:", temperaturas.ffill().tolist())

# --- Duplicados ---
print("\nFilas duplicadas en Titanic:", df_titanic.duplicated().sum())
# Ejemplo pequeño con duplicados
df_dup = pd.DataFrame({'id': [1, 2, 2, 3, 3], 'valor': ['a', 'b', 'b', 'c', 'd']})
print("\nDataFrame con duplicados:")
print(df_dup)
print("duplicated().sum():", df_dup.duplicated().sum())
print("\ndrop_duplicates() (filas idénticas):")
print(df_dup.drop_duplicates())
print("\ndrop_duplicates(subset=['id'], keep='last'):")
print(df_dup.drop_duplicates(subset=['id'], keep='last'))
