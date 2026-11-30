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

print("=== INVENTARIO ===")
print(df_inventory)

precio_p003 = df_inventory.loc['P003', 'Price']
print("\n3. Precio de P003:", precio_p003)
print("   Tipo:", type(precio_p003)) 

rango = df_inventory.loc['P002':'P004']
print("\n4. Filas de P002 a P004 (inclusive):")
print(rango)
print("   Dimensiones:", rango.shape, "| Tipo:", type(rango).__name__)

esquina = df_inventory.iloc[:3, :2]
print("\n5. Primeras 3 filas y 2 primeras columnas:")
print(esquina)
print("   Dimensiones:", esquina.shape, "| Tipo:", type(esquina).__name__)

serie = df_inventory.loc[:, 'Price']
print("\n   Extra: solo la columna Price ->", type(serie).__name__)

df_inventory.loc['P005', 'Stock'] = 0
print("\n6. Stock de P005 tras el cambio:", df_inventory.loc['P005', 'Stock'])
print(df_inventory)