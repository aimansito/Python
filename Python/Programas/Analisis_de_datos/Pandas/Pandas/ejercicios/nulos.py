import pandas as pd 

BASE = 'https://raw.githubusercontent.com/jgarcia314/'
df_titanic = pd.read_csv(BASE + 'analisis-datos-python-fp/main/data/raw/titanic.csv')

df = df_titanic.copy()

tipos_originales = df.dtypes

#columnas con nulos y su porcentaje
nulos = df.isnull().sum()
porcentaje = (nulos/len(df) * 100).round(2)
print("2. Columnas con nulos: ")
print(pd.DataFrame({'nulos': nulos, '%':porcentaje})[nulos>0])

# imputacion inteligente: mediana de age por clase , ransform da a cada fila la mediana de su clase
mediana_por_clase = df.groupby('Pclass')['Age'].transform('median')
df['Age'] = df['Age'].fillna(mediana_por_clase)
print("\n3.Medianas de edad usadas por clase: ")
print(df_titanic.groupby('Pclass')['Age'].median())

# imputacion simple: embarked con la moda 
moda_embarked = df['Embarked'].mode()[0]
df['Embarked'] = df['Embarked'].fillna(moda_embarked)
print("\n4.Moda de embarked: ",moda_embarked)


# Ingenieria binaria 
df['Has_Cabin'] = df['Cabin'].notna().astype(int)
df = df.drop(columns=['Cabin'])
print("\n5. Has_Cabin: ")
print(df['Has_Cabin'].value_counts())

# verificacion final
