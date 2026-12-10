# Ejemplo 3.11: combinar DataFrames con concat y merge (joins de SQL)

# Importamos pandas
import pandas as pd

# --- concat ---
df1 = pd.DataFrame({'ID': [1, 2, 3], 'Name': ['Alice', 'Bob', 'Carol']})
df2 = pd.DataFrame({'ID': [4, 5, 6], 'Name': ['David', 'Emma', 'Frank']})
df_info = pd.DataFrame({'Age': [28, 34, 25], 'City': ['New York', 'Los Angeles', 'Chicago']})

# Apilar filas (una tabla debajo de otra) y reiniciar el índice
print("concat axis=0:")
print(pd.concat([df1, df2], axis=0, ignore_index=True))
# Apilar columnas (una al lado de la otra)
print("\nconcat axis=1:")
print(pd.concat([df1, df_info], axis=1))
# Aviso: si el número de filas no coincide, salen NaN
print("\nconcat axis=1 con distinto nº de filas (aparecen NaN):")
print(pd.concat([df1, df_info.head(2)], axis=1))

# --- merge ---
df_customers = pd.DataFrame({
    'CustomerID': [1, 2, 3, 4],
    'Name': ['Alice', 'Bob', 'Carol', 'David']
})
df_orders = pd.DataFrame({
    'OrderID': [101, 102, 103, 104],
    # el CustomerID 5 no existe en df_customers
    'CustomerID': [1, 1, 2, 5],
    'Amount': [250, 400, 150, 300]
})

# inner: solo los que coinciden en las dos tablas
print("\n--- INNER ---")
print(pd.merge(df_customers, df_orders, on='CustomerID', how='inner'))
# left: todos los clientes + sus pedidos (NaN si no tienen)
print("\n--- LEFT ---")
df_left = pd.merge(df_customers, df_orders, on='CustomerID', how='left')
print(df_left)
# right: todos los pedidos + sus clientes
print("\n--- RIGHT ---")
print(pd.merge(df_customers, df_orders, on='CustomerID', how='right'))
# outer: todo lo de las dos tablas
print("\n--- OUTER (con indicator) ---")
print(pd.merge(df_customers, df_orders, on='CustomerID', how='outer', indicator=True))

# Clientes SIN ningún pedido: left join + filtrar nulos
print("\nClientes sin pedidos:")
print(df_left[df_left['OrderID'].isna()][['CustomerID', 'Name']])

# Claves con nombre distinto en cada tabla
df_pedidos2 = df_orders.rename(columns={'CustomerID': 'id_cliente'})
print("\nmerge con left_on / right_on:")
print(pd.merge(df_customers, df_pedidos2, left_on='CustomerID', right_on='id_cliente'))
