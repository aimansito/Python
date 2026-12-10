# Ejemplo 3.5: selección de columnas, .loc (etiquetas) e .iloc (posiciones)

# Importamos pandas
import pandas as pd

# DataFrame de clientes del temario
df_customers = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Carol', 'David'],
    'Age': [28, 34, 25, 45],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston'],
    'Income': [32000, 45000, 28000, 52000]
})

# --- Columnas ---
# Corchetes simples -> Serie
print("df['Age'] ->", type(df_customers['Age']).__name__)
# Corchetes dobles -> DataFrame
print("df[['Name','Income']] ->", type(df_customers[['Name', 'Income']]).__name__)
print(df_customers[['Name', 'Income']])

# Cambiamos el índice por códigos de cliente
df_customers.index = ['C001', 'C002', 'C003', 'C004']
print("\nCon índice personalizado:")
print(df_customers)

# --- .loc: por ETIQUETA, el rango INCLUYE el final ---
# Fila entera C001 (Serie)
print("\nloc['C001']:")
print(df_customers.loc['C001'])
# De C001 a C003 INCLUIDO, solo Name e Income
print("\nloc['C001':'C003', ['Name','Income']]:")
print(df_customers.loc['C001':'C003', ['Name', 'Income']])
# Un valor suelto (escalar)
print("\nIngresos de C002:", df_customers.loc['C002', 'Income'])

# --- .iloc: por POSICIÓN, el rango EXCLUYE el final ---
# Primera fila (equivale a 'C001')
print("\niloc[0]:")
print(df_customers.iloc[0])
# Filas 0,1,2 (la 3 NO) y columnas 0 y 3
print("\niloc[0:3, [0, 3]]:")
print(df_customers.iloc[0:3, [0, 3]])

# --- Modificar un valor con .loc ---
df_customers.loc['C004', 'Income'] = 55000
print("\nIngresos de C004 modificados:", df_customers.loc['C004', 'Income'])

# --- Error común: .loc[0] con índice no numérico ---
try:
    # Busca la ETIQUETA 0, que no existe
    df_customers.loc[0]
except KeyError:
    print("\ndf.loc[0] -> KeyError (no existe la etiqueta 0). Usa df.iloc[0].")
