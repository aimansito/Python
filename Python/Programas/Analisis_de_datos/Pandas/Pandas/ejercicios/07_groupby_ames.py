# Manos a la Obra (3.8): análisis del mercado inmobiliario de Ames con groupby
# Criterio: 1Fam ≈ 185.764 $, TwnhsE ≈ 181.959 $, Duplex ≈ 133.541 $;
#           barrio con más viviendas: NAmes (225); top 3: NoRidge, NridgHt, StoneBr

# Importamos pandas
import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 200)

BASE = 'https://raw.githubusercontent.com/jgarcia314/'
URL = BASE + 'analisis-datos-python-fp/main/data/raw/house_prices.csv'
cols = ['SalePrice', 'OverallQual', 'YearBuilt', 'GrLivArea',
        'Neighborhood', 'BldgType', 'BedroomAbvGr', 'FullBath',
        'LotArea', 'GarageCars']
df_ames = pd.read_csv(URL)[cols]

# 1. Precio medio de venta por tipo de edificio
precio_tipo = df_ames.groupby('BldgType')['SalePrice'].mean().sort_values(ascending=False)
print("1. Precio medio por tipo de edificio:")
print(precio_tipo.round(0))

# 2. Nº de viviendas y precio medio por barrio, de mayor a menor precio
por_barrio = (df_ames.groupby('Neighborhood')['SalePrice']
              .agg(['count', 'mean'])
              .sort_values('mean', ascending=False))
print("\n2. Viviendas y precio medio por barrio:")
print(por_barrio.round(0))
# idxmax devuelve la ETIQUETA (el nombre del barrio) del valor máximo
print("\nBarrio con más viviendas:", por_barrio['count'].idxmax(),
      f"({por_barrio['count'].max()})")

# 3. Top 5 más caros y top 5 más asequibles
print("\n3. Top 5 barrios más caros:")
print(por_barrio.head(5).round(0))
print("\nTop 5 barrios más asequibles:")
print(por_barrio.tail(5).sort_values('mean').round(0))

# 4. Resumen completo con un solo método (agg)
resumen = df_ames.groupby('BldgType')['SalePrice'].agg(['count', 'mean', 'min', 'max'])
print("\n4. Resumen de SalePrice por tipo de edificio:")
print(resumen.round(0))

# 5. Reto: precio por superficie (GrLivArea está en pies², no en m²)
df_ames['PrecioM2'] = df_ames['SalePrice'] / df_ames['GrLivArea']
precio_m2 = df_ames.groupby('Neighborhood')['PrecioM2'].mean().sort_values(ascending=False)
print("\n5. Precio medio por superficie y barrio:")
print(precio_m2.round(2))
