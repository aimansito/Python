# Manos a la Obra (3.10.4): ingeniería de features con el Titanic
# Criterio: 4 columnas nuevas correctas; comprobar Title_Simple con value_counts()

# Importamos pandas y numpy
import pandas as pd
import numpy as np

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 200)

# 1. Dataset Titanic
BASE = 'https://raw.githubusercontent.com/jgarcia314/'
df_titanic = pd.read_csv(BASE + 'analisis-datos-python-fp/main/data/raw/titanic.csv')

# 2. Tamaño de la familia: hermanos/pareja + padres/hijos + la propia persona
df_titanic['Family_Size'] = df_titanic['SibSp'] + df_titanic['Parch'] + 1

# 3. Is_Alone: 1 si viaja solo, 0 si no (True/False -> 1/0 con astype(int))
df_titanic['Is_Alone'] = (df_titanic['Family_Size'] == 1).astype(int)

# 4. Título extraído del nombre: "Braund, Mr. Owen Harris" -> "Mr"
#    regex: coma, espacio, letras (capturadas entre paréntesis) y un punto literal
df_titanic['Title'] = df_titanic['Name'].str.extract(r', ([A-Za-z]+)\.')

# 5. Title_Simple: mantenemos los 4 títulos comunes y el resto pasa a 'Other'
comunes = ['Mr', 'Mrs', 'Miss', 'Master']
df_titanic['Title_Simple'] = np.where(df_titanic['Title'].isin(comunes),
                                      df_titanic['Title'], 'Other')

# 6. Fare_Category con pd.cut en 4 tramos (umbrales ≈ cuartiles de Fare: 8, 15, 31)
#    el primer límite es -1 para incluir las tarifas de 0
df_titanic['Fare_Category'] = pd.cut(df_titanic['Fare'],
                                     bins=[-1, 8, 15, 31, df_titanic['Fare'].max()],
                                     labels=['Muy_Baja', 'Baja', 'Media', 'Alta'])

print("Nuevas columnas:")
print(df_titanic[['Name', 'Family_Size', 'Is_Alone', 'Title', 'Title_Simple', 'Fare', 'Fare_Category']].head())

# Verificación con value_counts
print("\nDistribución de Title_Simple:")
print(df_titanic['Title_Simple'].value_counts())
print("\nDistribución de Fare_Category:")
print(df_titanic['Fare_Category'].value_counts().sort_index())

# Bonus: ¿qué feature predice mejor la supervivencia?
print("\nSupervivencia por Title_Simple (%):")
print((df_titanic.groupby('Title_Simple')['Survived'].mean() * 100).round(1).sort_values(ascending=False))
print("\nSupervivencia por Is_Alone (%):")
print((df_titanic.groupby('Is_Alone')['Survived'].mean() * 100).round(1))
