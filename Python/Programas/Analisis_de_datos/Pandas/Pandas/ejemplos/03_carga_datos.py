# Ejemplo 3.4: carga de datos desde CSV (archivo local y URL)

# Importamos pandas
import pandas as pd
# io.StringIO permite tratar un texto como si fuera un archivo
from io import StringIO

# Ver todas las columnas y más ancho al imprimir
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 200)

# --- CSV con punto y coma y valores nulos, como en Europa ---
texto_csv = """ID;Name;Age;Date
1;Alice;28;2024-01-15
2;Bob;N/A;2024-02-20
3;Carol;25;2024-03-05
"""
# Leemos el texto como si fuera un archivo .csv
df = pd.read_csv(
    StringIO(texto_csv),
    # separador punto y coma
    sep=';',
    # 'N/A' se tratará como nulo (NaN)
    na_values=['N/A'],
    # convierte Date a tipo fecha
    parse_dates=['Date'],
    # usa la columna ID como índice
    index_col='ID'
)
print("CSV leído con parámetros:")
print(df)
print(df.dtypes)

# --- Carga desde URL (el dataset de Ames del temario) ---
BASE = 'https://raw.githubusercontent.com/jgarcia314/'
url = BASE + 'analisis-datos-python-fp/main/data/raw/house_prices.csv'
# Descargamos el CSV directamente desde internet
df_ames = pd.read_csv(url)
# shape[0] = filas, shape[1] = columnas
print(f"\nDataset cargado: {df_ames.shape[0]} filas x {df_ames.shape[1]} columnas")
# Mostramos 4 columnas y 3 filas
print(df_ames[['SalePrice', 'OverallQual', 'GrLivArea', 'Neighborhood']].head(3))

# --- Otros formatos (comentados porque necesitan archivos o librerías extra) ---
# df = pd.read_excel('archivo.xlsx', sheet_name='Sheet1')   # requiere openpyxl
# df = pd.read_json('archivo.json')
# df = pd.read_parquet('archivo.parquet')
# df = pd.read_html('https://es.wikipedia.org/wiki/...')[0]  # lista de tablas -> la primera
