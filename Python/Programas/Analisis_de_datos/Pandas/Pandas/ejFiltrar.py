import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 200)

datos = {
    "Product": ["Portátil", "Ratón", "Teclado", "Monitor", "Auriculares", "Webcam"],
    "Category": ["Ordenadores", "Periféricos", "Periféricos", "Pantallas", "Audio", "Periféricos"],
    "Price": [899.99, 19.99, 49.99, 189.00, 79.50, 59.90],
    "Stock": [12, 150, 80, 25, 40, 30],
}
codigos = ['P001', 'P002', 'P003', 'P004', 'P005', 'P006']
df_inventory = pd.DataFrame(datos, index=codigos)

df_inventory.loc['P005', 'Stock'] = 0

print("=== INVENTARIO ===")
print(df_inventory)

tradicional = df_inventory[(df_inventory['Price'] > 100) & (df_inventory['Stock'] > 5)]
print("\n2. Sintaxis tradicional:")
print(tradicional)

con_query = df_inventory.query('Price > 100 and Stock > 5')
print("\n3. Con .query():")
print(con_query)

print("\n¿Resultados idénticos?", tradicional.equals(con_query))

limite_stock = 10
bajo_stock = df_inventory.query('Stock < @limite_stock')
print(f"\n4. Productos con stock inferior a {limite_stock}:")
print(bajo_stock)

limite_stock = 30
print(f"\n   Con limite_stock = {limite_stock}:")
print(df_inventory.query('Stock < @limite_stock'))