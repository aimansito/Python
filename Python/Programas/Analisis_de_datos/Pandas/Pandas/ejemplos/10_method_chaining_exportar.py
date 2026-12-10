# Ejemplo 3.12 y 3.13: method chaining, .pipe() y exportación de datos

# Importamos pandas y os (para la carpeta de salida)
import pandas as pd
import os

# Ver todas las columnas al imprimir
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 200)

BASE = 'https://raw.githubusercontent.com/jgarcia314/'
url_titanic = BASE + 'analisis-datos-python-fp/main/data/raw/titanic.csv'
df_titanic = pd.read_csv(url_titanic)

# --- Nivel 1: paso a paso con variables temporales ---
df_temp1 = df_titanic[df_titanic['Age'].notna()]
df_temp2 = df_temp1[df_temp1['Age'] >= 18]
df_temp3 = df_temp2.groupby('Pclass')['Fare'].mean()
resultado_final = df_temp3.sort_values(ascending=False)

# --- Nivel 2: method chaining (sin variables temporales) ---
resultado = (df_titanic
    # paso 1: quitar nulos de Age
    .dropna(subset=['Age'])
    # paso 2: solo adultos (x = DataFrame en este punto)
    .loc[lambda x: x['Age'] >= 18]
    # paso 3: agrupar por clase
    .groupby('Pclass')['Fare']
    # paso 4: media
    .mean()
    # paso 5: ordenar
    .sort_values(ascending=False)
)
print("Tarifa media de adultos por clase:")
print(resultado.round(4))
print("¿Igual que paso a paso?", resultado.equals(resultado_final))

# --- Con query dentro de la cadena ---
complex_analysis = (df_titanic
    .query("Age.notna() and Fare > 0")
    .assign(
        Age_Group=lambda x: pd.cut(x['Age'], bins=[0, 18, 50, 100],
                                   labels=['Minor', 'Adult', 'Senior'])
    )
    .groupby(['Age_Group', 'Pclass'], observed=True)
    .agg({'Survived': 'mean', 'Fare': ['mean', 'median']})
    .round(2)
)
print("\nAnálisis por grupo de edad y clase:")
print(complex_analysis)

# --- Nivel 3: .pipe() con funciones reutilizables ---
def clean_basic_data(df):
    # Quita filas con nulos en columnas clave
    return df.dropna(subset=['Age', 'Fare', 'Embarked'])

def add_demographic_features(df):
    # Trabajamos sobre una copia para no tocar el original
    df_copy = df.copy()
    df_copy['Is_Adult'] = df_copy['Age'] >= 18
    df_copy['Family_Size'] = df_copy['SibSp'] + df_copy['Parch'] + 1
    df_copy['Is_Alone'] = df_copy['Family_Size'] == 1
    return df_copy

def filter_paying_passengers(df, min_fare=0):
    # Solo pasajeros que pagaron más de min_fare
    return df[df['Fare'] > min_fare]

df_procesado = (df_titanic
    .pipe(clean_basic_data)
    .pipe(add_demographic_features)
    # los argumentos extra se pasan después de la función
    .pipe(filter_paying_passengers, min_fare=5)
    .assign(Fare_Category=lambda x: pd.cut(x['Fare'],
                                           bins=[0, 10, 30, 100, 1000],
                                           labels=['Economy', 'Standard', 'High', 'Premium']))
)
print("\nPipeline con pipe:")
print(df_procesado[['Name', 'Age', 'Fare', 'Is_Adult', 'Family_Size', 'Fare_Category']].head())

# --- Exportar (a una carpeta 'salida' junto a este script) ---
carpeta = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'salida')
os.makedirs(carpeta, exist_ok=True)

df_export = df_titanic[['Name', 'Sex', 'Age', 'Survived']].head(100)
# CSV sin el índice
df_export.to_csv(os.path.join(carpeta, 'titanic_export.csv'), index=False)
# CSV europeo (punto y coma), solo 2 columnas
df_export.to_csv(os.path.join(carpeta, 'titanic_custom.csv'), index=False, sep=';',
                 encoding='utf-8', columns=['Name', 'Age'])
# JSON como lista de registros
df_export.to_json(os.path.join(carpeta, 'titanic_export.json'), orient='records', indent=2)
# Lista de diccionarios (una por fila)
dict_export = df_export.to_dict('records')
print("\nPrimer registro como diccionario:", dict_export[0])
# Excel (necesita openpyxl instalado)
try:
    df_export.to_excel(os.path.join(carpeta, 'titanic_export.xlsx'), index=False, sheet_name='Pasajeros')
    print("Excel exportado")
except ImportError:
    print("Para exportar a Excel instala openpyxl: python -m pip install openpyxl")
print("Archivos guardados en:", carpeta)
