# Soluciones de pruebas/enunciados.md
# Los "assert" comprueban que el resultado es el correcto (si falla, lanza AssertionError)

# Importamos pandas y numpy
import pandas as pd
import numpy as np

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 200)

ventas = pd.DataFrame({
    'Fecha':    ['2024-01-05', '2024-01-05', '2024-01-12', '2024-02-02', '2024-02-02',
                 '2024-02-15', '2024-03-01', '2024-03-01', '2024-03-20', '2024-03-20'],
    'Tienda':   ['Madrid', 'Sevilla', 'Madrid', 'Valencia', 'Sevilla',
                 'Madrid', 'Valencia', 'Madrid', 'Sevilla', 'Sevilla'],
    'Producto': ['Café', 'Té', 'Café', 'Zumo', 'Café', 'Té', 'Café', 'Zumo', 'Té', 'Té'],
    'Unidades': [10, 5, 8, None, 12, 7, 9, 4, 6, 6],
    'Precio':   [2.5, 1.8, 2.5, 3.0, 2.5, 1.8, 2.5, 3.0, 1.8, 1.8],
    'Vendedor': [' ana ', 'LUIS', 'Ana', 'marta', 'luis', 'ANA', 'Marta ', 'ana', 'Luis', 'Luis'],
})
tiendas = pd.DataFrame({
    'Tienda':   ['Madrid', 'Sevilla', 'Valencia', 'Bilbao'],
    'Gerente':  ['Pérez', 'Gómez', 'Ruiz', 'Etxeberria'],
    'Metros2':  [120, 80, 95, 110],
})
# Guardamos una copia sin tocar para el reto final
ventas_original = ventas.copy()

# ============ BLOQUE A ============
print("1. Ritual HID")
print(ventas.head())
ventas.info()
print(ventas.describe())
# 10 filas x 6 columnas; Unidades tiene 1 nulo; Fecha es texto (object/str)
assert ventas.shape == (10, 6)
assert ventas['Unidades'].isnull().sum() == 1

print("\n2. Tienda y Unidades de las 3 primeras filas")
# .loc con etiquetas: el índice es 0..9 y el rango 0:2 INCLUYE el 2
con_loc = ventas.loc[0:2, ['Tienda', 'Unidades']]
# .iloc con posiciones: 0:3 EXCLUYE el 3; Tienda es la columna 1 y Unidades la 3
con_iloc = ventas.iloc[0:3, [1, 3]]
print(con_loc)
assert con_loc.equals(con_iloc)

print("\n3. Fecha como datetime")
ventas['Fecha'] = pd.to_datetime(ventas['Fecha'])
print(ventas['Fecha'].dtype)

# ============ BLOQUE B ============
print("\n4. Vendedor limpio")
# strip quita los espacios y capitalize pone la primera letra en mayúscula
ventas['Vendedor'] = ventas['Vendedor'].str.strip().str.capitalize()
print(sorted(ventas['Vendedor'].unique()))
assert sorted(ventas['Vendedor'].unique()) == ['Ana', 'Luis', 'Marta']

print("\n5. Duplicados")
print("Filas duplicadas:", ventas.duplicated().sum())
# keep=False marca TODAS las copias, para verlas
print(ventas[ventas.duplicated(keep=False)])
ventas = ventas.drop_duplicates()
assert len(ventas) == 9

print("\n6. Nulo de Unidades con la mediana de su producto")
mediana_producto = ventas.groupby('Producto')['Unidades'].transform('median')
ventas['Unidades'] = ventas['Unidades'].fillna(mediana_producto)
# El nulo era de Zumo, cuyo único otro valor es 4 -> mediana 4
print(ventas[ventas['Producto'] == 'Zumo'])
assert ventas['Unidades'].isnull().sum() == 0

# ============ BLOQUE C ============
print("\n7. Café con más de 8 unidades")
trad = ventas[(ventas['Producto'] == 'Café') & (ventas['Unidades'] > 8)]
qry = ventas.query("Producto == 'Café' and Unidades > 8")
print(trad)
assert trad.equals(qry) and len(trad) == 3

print("\n8. Madrid o Valencia con precio entre 2 y 3")
r8 = ventas[ventas['Tienda'].isin(['Madrid', 'Valencia']) & ventas['Precio'].between(2, 3)]
print(r8)
assert len(r8) == 5

print("\n9. Vendedor distinto de Ana")
r9 = ventas[~(ventas['Vendedor'] == 'Ana')]
print(r9)
assert len(r9) == 5

# ============ BLOQUE D ============
print("\n10-13. Nuevas columnas")
ventas['Importe'] = ventas['Unidades'] * ventas['Precio']
# .dt da acceso a las partes de una fecha (igual que .str para el texto)
ventas['Mes'] = ventas['Fecha'].dt.month
ventas['Tamaño'] = pd.cut(ventas['Importe'], bins=[0, 15, 25, np.inf],
                          labels=['Pequeña', 'Mediana', 'Grande'])
ventas['Oferta'] = np.where(ventas['Precio'] < 2, 'Sí', 'No')
print(ventas)

# ============ BLOQUE E ============
print("\n14. Importe total por tienda")
r14 = ventas.groupby('Tienda')['Importe'].sum().sort_values(ascending=False)
print(r14)
assert r14.index[0] == 'Madrid'

print("\n15. Resumen por producto con un solo agg")
# agg con nombre_nuevo=(columna, función): "named aggregation"
r15 = ventas.groupby('Producto').agg(
    n_ventas=('Importe', 'count'),
    unidades=('Unidades', 'sum'),
    importe_medio=('Importe', 'mean')
).round(2)
print(r15)

print("\n16. Porcentaje de cada venta sobre el total de su tienda")
total_tienda = ventas.groupby('Tienda')['Importe'].transform('sum')
ventas['Pct_Tienda'] = (ventas['Importe'] / total_tienda * 100).round(1)
print(ventas[['Tienda', 'Importe', 'Pct_Tienda']])
# Los porcentajes de cada tienda deben sumar 100
assert (ventas.groupby('Tienda')['Pct_Tienda'].sum().round(0) == 100).all()

print("\n17. Vendedor con más importe")
por_vendedor = ventas.groupby('Vendedor')['Importe'].sum()
print(por_vendedor)
print("Mejor vendedor:", por_vendedor.idxmax())

# ============ BLOQUE F ============
print("\n18. Merge con tiendas")
# Para que salga Bilbao (sin ventas) hay que conservar TODAS las tiendas:
# tiendas a la izquierda + how='left' (o ventas a la izquierda + how='right')
importe_tienda = ventas.groupby('Tienda')['Importe'].sum().reset_index()
r18 = pd.merge(tiendas, importe_tienda, on='Tienda', how='left').fillna({'Importe': 0})
print(r18)
assert r18.loc[r18['Tienda'] == 'Bilbao', 'Importe'].iloc[0] == 0

print("\n19. Ventas por m²")
r18['Ventas_m2'] = (r18['Importe'] / r18['Metros2']).round(3)
print(r18.sort_values('Ventas_m2', ascending=False))

print("\n20. Reto final en una sola cadena")
reto = (ventas_original
    .drop_duplicates()
    .dropna(subset=['Unidades'])
    .assign(
        Fecha=lambda x: pd.to_datetime(x['Fecha']),
        Importe=lambda x: x['Unidades'] * x['Precio']
    )
    # primer trimestre: meses 1, 2 y 3
    .loc[lambda x: x['Fecha'].dt.quarter == 1]
    .groupby(['Tienda', 'Producto'])['Importe']
    .mean()
    .round(2)
)
print(reto)

print("\n✔ Todas las comprobaciones han pasado")
