# Ejemplo 3.3.2: el DataFrame y el ritual HID (Head -> Info -> Describe)

# Importamos pandas y numpy
import pandas as pd
import numpy as np

# Diccionario: cada clave es una columna y cada lista son sus valores
customer_data = {
    'Name': ['Alice', 'Bob', 'Carol', 'David'],
    'Age': [28, 34, 25, 45],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston'],
    'Income': [32000, 45000, 28000, 52000]
}
# Convertimos el diccionario en DataFrame
df_customers = pd.DataFrame(customer_data)

# --- Atributos de estructura ---
# (filas, columnas); es un atributo, NO lleva paréntesis
print("shape:", df_customers.shape)
# Nombres de las columnas
print("columns:", list(df_customers.columns))
# Etiquetas de las filas
print("index:", list(df_customers.index))
# Tipo de cada columna
print("dtypes:")
print(df_customers.dtypes)

# --- Ritual HID ---
# H: primeras 2 filas (por defecto serían 5)
print("\n=== HEAD ===")
print(df_customers.head(2))

# I: tipos, nulos y memoria (info() ya imprime solo, sin print)
print("\n=== INFO ===")
df_customers.info()

# D: estadísticas de las columnas numéricas
print("\n=== DESCRIBE ===")
print(df_customers.describe())

# Últimas 2 filas
print("\n=== TAIL ===")
print(df_customers.tail(2))

# Cada columna de un DataFrame es una Serie
print("\nTipo de df_customers['Age']:", type(df_customers['Age']).__name__)

# Error común: columna numérica leída como texto por un valor raro
df_malo = pd.DataFrame({'Precio': ['10', '20', 'N/A', '40']})
# dtype object/str: los cálculos numéricos no funcionan
print("\nTipo de 'Precio' con un 'N/A' dentro:", df_malo['Precio'].dtype)
# pd.to_numeric con errors='coerce' convierte lo que no es número en NaN
df_malo['Precio'] = pd.to_numeric(df_malo['Precio'], errors='coerce')
print("Después de pd.to_numeric:", df_malo['Precio'].dtype, "-> media:", df_malo['Precio'].mean())
