# Manos a la Obra (3.5): selección precisa con .loc e .iloc (inventario de electrónica)
# Criterio: P002-P004 = 3 filas, .iloc[:3, :2] = 3 filas x 2 columnas

# Importamos pandas
import pandas as pd

# 1. DataFrame con 6 productos
datos = {
    "Product": ["Portátil", "Ratón", "Teclado", "Monitor", "Auriculares", "Webcam"],
    "Category": ["Ordenadores", "Periféricos", "Periféricos", "Pantallas", "Audio", "Periféricos"],
    "Price": [899.99, 19.99, 49.99, 189.00, 79.50, 59.90],
    "Stock": [12, 150, 80, 25, 40, 30],
}
# 2. Índice con los códigos de producto
codigos = ['P001', 'P002', 'P003', 'P004', 'P005', 'P006']
df_inventory = pd.DataFrame(datos, index=codigos)
print("=== INVENTARIO ===")
print(df_inventory)

# 3. Precio de P003 con .loc -> un valor suelto (escalar)
precio_p003 = df_inventory.loc['P003', 'Price']
print("\n3. Precio de P003:", precio_p003, "| Tipo:", type(precio_p003).__name__)

# 4. De P002 a P004 con .loc (el final SÍ se incluye)
rango = df_inventory.loc['P002':'P004']
print("\n4. Filas P002 a P004 (inclusive):")
print(rango)
print("   Dimensiones:", rango.shape, "| Tipo:", type(rango).__name__)

# 5. Primeras 3 filas y 2 primeras columnas con .iloc (el final NO se incluye)
esquina = df_inventory.iloc[:3, :2]
print("\n5. iloc[:3, :2]:")
print(esquina)
print("   Dimensiones:", esquina.shape, "| Tipo:", type(esquina).__name__)

# 6. Reto: stock de P005 a 0 con .loc
df_inventory.loc['P005', 'Stock'] = 0
print("\n6. Stock de P005 tras el cambio:", df_inventory.loc['P005', 'Stock'])
