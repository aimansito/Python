# Manos a la Obra (3.6.4): practicando .query() sobre df_inventory
# Criterio: tradicional y query dan lo mismo; la consulta dinámica devuelve los de bajo stock

# Importamos pandas
import pandas as pd

# 1. El inventario del ejercicio 4 (con el stock de P005 ya a 0)
datos = {
    "Product": ["Portátil", "Ratón", "Teclado", "Monitor", "Auriculares", "Webcam"],
    "Category": ["Ordenadores", "Periféricos", "Periféricos", "Pantallas", "Audio", "Periféricos"],
    "Price": [899.99, 19.99, 49.99, 189.00, 79.50, 59.90],
    "Stock": [12, 150, 80, 25, 40, 30],
}
df_inventory = pd.DataFrame(datos, index=['P001', 'P002', 'P003', 'P004', 'P005', 'P006'])
df_inventory.loc['P005', 'Stock'] = 0

# 2. Sintaxis tradicional: precio > 100 y stock > 5
tradicional = df_inventory[(df_inventory['Price'] > 100) & (df_inventory['Stock'] > 5)]
print("2. Sintaxis tradicional:")
print(tradicional)

# 3. La misma consulta con query
con_query = df_inventory.query('Price > 100 and Stock > 5')
print("\n3. Con .query():")
print(con_query)
print("\n¿Resultados idénticos?", tradicional.equals(con_query))

# 4. Consulta dinámica con una variable externa (@)
limite_stock = 10
bajo_stock = df_inventory.query('Stock < @limite_stock')
print(f"\n4. Productos con stock inferior a {limite_stock}:")
print(bajo_stock)
