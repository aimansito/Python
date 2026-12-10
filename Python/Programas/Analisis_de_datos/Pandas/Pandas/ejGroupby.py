import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 200)

BASE = 'https://raw.githubusercontent.com/jgarcia314/'
URL = BASE + 'analisis-datos-python-fp/main/data/raw/house_prices.csv'
df_ames = pd.read_csv(URL)

cols = ['SalePrice', 'OverallQual', 'YearBuilt', 'GrLivArea',
        'Neighborhood', 'BldgType', 'BedroomAbvGr', 'FullBath',
        'LotArea', 'GarageCars']
df_ames = df_ames[cols]

# 1. Precio medio de venta por tipo de edificio
precio_tipo = df_ames.groupby('BldgType')['SalePrice'].mean().sort_values(ascending=False)
print("1. Precio medio por tipo de edificio:")
print(precio_tipo.round(0))

# 2. Número de viviendas y precio medio por barrio (de mayor a menor precio)
por_barrio = df_ames.groupby('Neighborhood')['SalePrice'].agg(['count', 'mean'])
por_barrio = por_barrio.sort_values('mean', ascending=False)
print("\n2. Viviendas y precio medio por barrio:")
print(por_barrio.round(0))

# Barrio con más viviendas
print("\nBarrio con más viviendas:", por_barrio['count'].idxmax(),
      f"({por_barrio['count'].max()})")

# 3. Top 5 barrios más caros y más asequibles
print("\n3. Top 5 barrios más caros:")
print(por_barrio.head(5).round(0))
print("\nTop 5 barrios más asequibles:")
print(por_barrio.tail(5).sort_values('mean').round(0))

# 4. Resumen completo de SalePrice por tipo de edificio con un solo método
resumen = df_ames.groupby('BldgType')['SalePrice'].agg(['count', 'mean', 'min', 'max'])
print("\n4. Resumen de SalePrice por tipo de edificio:")
print(resumen.round(0))

# 5. Reto: precio por metro cuadrado y su media por barrio
df_ames['PrecioM2'] = df_ames['SalePrice'] / df_ames['GrLivArea']
precio_m2 = df_ames.groupby('Neighborhood')['PrecioM2'].mean().sort_values(ascending=False)
print("\n5. Precio medio por m2 (pie2) por barrio:")
print(precio_m2.round(2))
