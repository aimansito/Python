import pandas as pd 

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 200)

BASE = 'https://raw.githubusercontent.com/jgarcia314/'
URL = BASE + 'analisis-datos-python-fp/main/data/raw/house_prices.csv'
df_ames = pd.read_csv(URL)

print("Dimensiones originales:", df_ames.shape)

cols = ['SalePrice', 'OverallQual', 'YearBuilt', 'GrLivArea',
        'Neighborhood', 'BldgType', 'BedroomAbvGr', 'FullBath',
        'LotArea', 'GarageCars']
df_ames = df_ames[cols]

print("\n=== HEAD ===")
print(df_ames.head())

print("\n=== INFO ===")
df_ames.info()  

print("\n=== DESCRIBE ===")
print(df_ames.describe())

filas, columnas = df_ames.shape          # shape es una tupla (filas, columnas)
print("\n=== RESPUESTAS ===")
print(f"Filas: {filas}  |  Columnas: {columnas}")

# isnull() marca True donde falta un dato; sum() cuenta los True
# de cada columna, y el segundo sum() los suma todos.
print("Total de valores nulos:", df_ames.isnull().sum().sum())

# dtypes muestra el tipo de cada columna
print("\nTipos de cada columna:")
print(df_ames.dtypes)

# Precio medio de venta
print(f"\nPrecio medio de venta: {df_ames['SalePrice'].mean():,.2f} $")
