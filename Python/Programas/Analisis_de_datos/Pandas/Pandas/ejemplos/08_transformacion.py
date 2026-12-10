# Ejemplo 3.10: crear columnas (directa, assign, loc), apply y operaciones con texto

# Importamos pandas y numpy
import pandas as pd
import numpy as np

# Ver todas las columnas al imprimir
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 200)

df_customers = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Carol', 'David'],
    'Age': [28, 34, 25, 45],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston'],
    'Income': [32000, 45000, 28000, 52000]
})

# --- Enfoque 1: asignación directa (modifica el DataFrame) ---
df_customers['monthly_income'] = (df_customers['Income'] / 12).round(2)
df_customers['is_senior'] = df_customers['Age'] >= 60
print("Asignación directa:")
print(df_customers)

# --- Enfoque 2: assign (devuelve una COPIA, para chaining) ---
df_enriquecido = df_customers.assign(
    # lambda x: x es el DataFrame en ese momento
    income_category=lambda x: pd.cut(x['Income'],
                                     bins=[0, 30000, 50000, 100000],
                                     labels=['Low', 'Medium', 'High'])
)
print("\nCon assign + pd.cut:")
print(df_enriquecido[['Name', 'Income', 'income_category']])
print("¿El original tiene income_category?", 'income_category' in df_customers.columns)

# assign + np.where dentro de una cadena
resultado = (df_customers
    .query("Age >= 18")
    .assign(categoria=lambda x: np.where(x['Income'] > 40000, 'Premium', 'Estándar'))
    .groupby('categoria')['monthly_income']
    .mean()
    .round(2)
)
print("\nIngreso mensual medio por categoría:")
print(resultado)

# --- Enfoque 3: asignación condicional con .loc ---
df_customers['segment'] = 'No definido'
df_customers.loc[df_customers['Income'] < 30000, 'segment'] = 'Economy'
df_customers.loc[df_customers['Income'].between(30000, 50000), 'segment'] = 'Medium'
df_customers.loc[df_customers['Income'] > 50000, 'segment'] = 'Premium'
print("\nSegmento con .loc:")
print(df_customers[['Name', 'Income', 'segment']])

# --- apply sobre una columna (recibe un valor) ---
BASE = 'https://raw.githubusercontent.com/jgarcia314/'
df_titanic = pd.read_csv(BASE + 'analisis-datos-python-fp/main/data/raw/titanic.csv')

def classify_fare(fare):
    # Clasifica la tarifa en 4 tipos
    if pd.isna(fare):
        return 'Unknown'
    elif fare < 10:
        return 'Economy'
    elif fare < 30:
        return 'Standard'
    else:
        return 'Premium'

df_titanic['Fare_Class'] = df_titanic['Fare'].apply(classify_fare)
print("\nPasajeros por Fare_Class (apply sobre columna):")
print(df_titanic.groupby('Fare_Class').size())

# --- apply con axis=1 (recibe la FILA entera) ---
def calculate_score(row):
    # Suma puntos según varias columnas de la fila
    score = 0
    if row['Pclass'] == 1:
        score += 3
    if row['Sex'] == 'female':
        score += 2
    if row['Age'] < 18:
        score += 1
    return score

df_titanic['Priority_Score'] = df_titanic.apply(calculate_score, axis=1)

# La misma lógica SIN apply (vectorizada, mucho más rápida)
score_vectorizado = (np.where(df_titanic['Pclass'] == 1, 3, 0)
                   + np.where(df_titanic['Sex'] == 'female', 2, 0)
                   + np.where(df_titanic['Age'] < 18, 1, 0))
print("¿apply == vectorizado?", (df_titanic['Priority_Score'] == score_vectorizado).all())

# --- Operaciones con texto (.str) ---
# Mayúsculas
print("\nSex en mayúsculas:", df_titanic['Sex'].str.upper().head(3).tolist())
# Extraer el título con regex: ', ' + letras (capturadas) + '.'
df_titanic['Title'] = df_titanic['Name'].str.extract(r', ([A-Za-z]+)\.')
print("Títulos:", df_titanic['Title'].head(5).tolist())
# ¿Contiene 'Mr.'?
tiene_mr = df_titanic['Name'].str.contains(r'Mr\.', na=False)
print("Pasajeros con 'Mr.':", tiene_mr.sum())
# map: traducción segura de categorías
df_titanic['Sex_ES'] = df_titanic['Sex'].map({'male': 'hombre', 'female': 'mujer'})
# Longitud del nombre
df_titanic['Name_Length'] = df_titanic['Name'].str.len()
# Apellido: lo que va antes de la coma
df_titanic['Apellido'] = df_titanic['Name'].str.split(',').str[0]
print(df_titanic[['Name', 'Title', 'Sex_ES', 'Name_Length', 'Apellido']].head(3))

# Por qué replace es peligroso para traducir categorías
print("\nreplace('male','hombre') en 'female' ->",
      pd.Series(['female']).str.replace('male', 'hombre')[0])
