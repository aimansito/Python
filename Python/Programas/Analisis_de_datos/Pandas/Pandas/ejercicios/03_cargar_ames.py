# Manos a la Obra (3.4): cargando datos reales (agencia inmobiliaria de Ames, Iowa)
# Criterio: 1460 filas x 10 columnas, sin nulos, SalePrice.mean() ≈ 180.921 $

# Importamos pandas
import pandas as pd

# Ver todas las columnas al imprimir
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 200)

# 1. Cargamos el dataset desde el repositorio del libro
BASE = 'https://raw.githubusercontent.com/jgarcia314/'
URL = BASE + 'analisis-datos-python-fp/main/data/raw/house_prices.csv'
df_ames = pd.read_csv(URL)
print("Dimensiones originales:", df_ames.shape)

# 2. Nos quedamos con 10 columnas y sobrescribimos df_ames
cols = ['SalePrice', 'OverallQual', 'YearBuilt', 'GrLivArea',
        'Neighborhood', 'BldgType', 'BedroomAbvGr', 'FullBath',
        'LotArea', 'GarageCars']
df_ames = df_ames[cols]

# 3. Ritual HID
print("\n=== HEAD ===")
print(df_ames.head())
print("\n=== INFO ===")
df_ames.info()
print("\n=== DESCRIBE ===")
print(df_ames.describe().round(2))

# 4. Respuestas
# shape es una tupla: la desempaquetamos en dos variables
filas, columnas = df_ames.shape
print("\n=== RESPUESTAS ===")
print(f"Filas: {filas} | Columnas: {columnas}")
# isnull() -> True donde falta; el primer sum() cuenta por columna, el segundo suma todo
print("Total de valores nulos:", df_ames.isnull().sum().sum())
# select_dtypes separa numéricas y de texto
print("Columnas numéricas:", df_ames.select_dtypes(include='number').columns.tolist())
print("Columnas de texto:", df_ames.select_dtypes(exclude='number').columns.tolist())
print(f"Precio medio de venta: {df_ames['SalePrice'].mean():,.2f} $")
