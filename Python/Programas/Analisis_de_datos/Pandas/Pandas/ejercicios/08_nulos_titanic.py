# Manos a la Obra (3.9.2): limpieza de datos con nulos (Titanic)
# Criterio: 0 nulos al final y las columnas imputadas conservan su dtype

# Importamos pandas
import pandas as pd

BASE = 'https://raw.githubusercontent.com/jgarcia314/'
df_titanic = pd.read_csv(BASE + 'analisis-datos-python-fp/main/data/raw/titanic.csv')

# 1. Trabajamos sobre una copia
df = df_titanic.copy()
# Guardamos los tipos originales para comprobarlos al final
tipos_originales = df.dtypes

# 2. Columnas con nulos y su porcentaje
nulos = df.isnull().sum()
porcentaje = (nulos / len(df) * 100).round(2)
print("2. Columnas con nulos:")
print(pd.DataFrame({'nulos': nulos, '%': porcentaje})[nulos > 0])

# 3. Imputación inteligente: mediana de Age POR CLASE
# transform('median') da a cada fila la mediana de su clase
mediana_por_clase = df.groupby('Pclass')['Age'].transform('median')
df['Age'] = df['Age'].fillna(mediana_por_clase)
print("\n3. Medianas de edad usadas por clase:")
print(df_titanic.groupby('Pclass')['Age'].median())

# 4. Imputación simple: Embarked con la moda (el valor más frecuente)
moda_embarked = df['Embarked'].mode()[0]
df['Embarked'] = df['Embarked'].fillna(moda_embarked)
print("\n4. Moda de Embarked:", moda_embarked)

# 5. Ingeniería binaria: Has_Cabin = 1 si hay dato, 0 si es nulo
df['Has_Cabin'] = df['Cabin'].notna().astype(int)
# Eliminamos la columna Cabin original
df = df.drop(columns=['Cabin'])
print("\n5. Has_Cabin:")
print(df['Has_Cabin'].value_counts())

# 6. Verificación final
print("\n6. Nulos totales en el dataset final:", df.isnull().sum().sum())
print("Tipo de Age: antes", tipos_originales['Age'], "-> ahora", df['Age'].dtype)
print("Tipo de Embarked: antes", tipos_originales['Embarked'], "-> ahora", df['Embarked'].dtype)
print("Dimensiones finales:", df.shape)
