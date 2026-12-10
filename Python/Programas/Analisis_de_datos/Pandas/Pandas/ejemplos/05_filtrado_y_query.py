# Ejemplo 3.6: filtrado booleano, operadores & | ~, métodos de conveniencia y .query()

# Importamos pandas
import pandas as pd

# DataFrame de clientes del temario
df_customers = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Carol', 'David'],
    'Age': [28, 34, 25, 45],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston'],
    'Income': [32000, 45000, 28000, 52000]
})

# --- Condición simple en dos pasos ---
# Paso 1: Serie de True/False
mascara = df_customers['Age'] > 30
print("Máscara Age > 30:")
print(mascara)
# Paso 2: aplicar el filtro
print("\nClientes mayores de 30:")
print(df_customers[mascara])

# --- Condiciones múltiples (cada condición ENTRE PARÉNTESIS) ---
# AND: mayores de 30 Y con ingresos > 40000
print("\nAND (&):")
print(df_customers[(df_customers['Age'] > 30) & (df_customers['Income'] > 40000)])
# OR: menores de 30 O con ingresos > 50000
print("\nOR (|):")
print(df_customers[(df_customers['Age'] < 30) | (df_customers['Income'] > 50000)])
# NOT: todos menos los de New York
print("\nNOT (~):")
print(df_customers[~(df_customers['City'] == 'New York')])

# --- Métodos de conveniencia ---
# isin: la ciudad está en la lista
print("\nisin:")
print(df_customers[df_customers['City'].isin(['New York', 'Los Angeles'])])
# between: edad entre 25 y 35, ambos incluidos
print("\nbetween(25, 35):")
print(df_customers[df_customers['Age'].between(25, 35)])
# str.contains: el nombre contiene una 'a' (sin distinguir mayúsculas)
print("\nstr.contains('a'):")
print(df_customers[df_customers['Name'].str.contains('a', case=False)])
# str.startswith: la ciudad empieza por 'N'
print("\nstr.startswith('N'):")
print(df_customers[df_customers['City'].str.startswith('N')])

# --- .query(): la misma consulta, más legible ---
df_trad = df_customers[(df_customers['Age'] > 30) & (df_customers['Income'] > 40000)]
df_query = df_customers.query("Age > 30 and Income > 40000")
print("\n¿Tradicional == query?", df_trad.equals(df_query))

# Variable externa con @
min_age = 30
print("\nquery con @min_age:")
print(df_customers.query("Age > @min_age"))

# Operador in con una lista
ciudades_interes = ['New York', 'Chicago']
print("\nquery con in:")
print(df_customers.query("City in @ciudades_interes"))

# --- Por qué NO se puede usar 'and' con Series ---
try:
    df_customers[(df_customers['Age'] > 30) and (df_customers['Income'] > 40000)]
except ValueError as error:
    print("\nUsar 'and' con Series da ValueError:", error)
