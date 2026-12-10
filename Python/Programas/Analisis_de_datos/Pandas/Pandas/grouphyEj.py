import DataFrame as df 

# 1. Precio medio de venta por tipo de edificio
precio_tipo = df_ames.groupby('BldgType')['SalePrice'].mean().sort_values(ascending=False)

# 2. Número de viviendas y precio medio por barrio (de mayor a menor precio)
por_barrio = df_ames.groupby('Neighborhood')['SalePrice'].agg(['count', 'mean'])
por_barrio = por_barrio.sort_values('mean', ascending=False)

# 3. Top 5 más caros y más asequibles
print(por_barrio.head(5))                       # más caros
print(por_barrio.tail(5).sort_values('mean'))   # más baratos

# 4. Resumen completo con un solo método: agg
resumen = df_ames.groupby('BldgType')['SalePrice'].agg(['count', 'mean', 'min', 'max'])

# 5. Reto: nueva columna PrecioM2 y su media por barrio
df_ames['PrecioM2'] = df_ames['SalePrice'] / df_ames['GrLivArea']
precio_m2 = df_ames.groupby('Neighborhood')['PrecioM2'].mean().sort_values(ascending=False)