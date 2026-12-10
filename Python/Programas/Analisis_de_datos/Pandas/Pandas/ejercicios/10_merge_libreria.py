# Manos a la Obra (3.11): combinando datasets de una librería
# Criterio: el DataFrame final tiene 4 filas y Hopscotch (978-0-4) aparece con 0 ventas

# Importamos pandas
import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 200)

# Datasets de la librería (del temario)
df_books = pd.DataFrame({
    'ISBN': ['978-0-1', '978-0-2', '978-0-3', '978-0-4'],
    'Title': ['1984', 'One Hundred Years of Solitude', 'Don Quixote', 'Hopscotch'],
    'Author': ['Orwell', 'García Márquez', 'Cervantes', 'Cortázar']
})
df_sales = pd.DataFrame({
    'SaleID': [1, 2, 3, 4, 5],
    'ISBN': ['978-0-1', '978-0-1', '978-0-2', '978-0-5', '978-0-3'],
    'Quantity': [2, 1, 3, 1, 2],
    'Price': [15, 15, 20, 10, 18]
})
# el ISBN '978-0-5' no existe en df_books
df_inventario = pd.DataFrame({
    'ISBN': ['978-0-1', '978-0-2', '978-0-3', '978-0-4'],
    'Stock': [10, 5, 8, 12]
})

# 1. LEFT JOIN de ventas con libros: se conservan TODAS las ventas
ventas_libros = pd.merge(df_sales, df_books, on='ISBN', how='left')
print("1. LEFT JOIN df_sales + df_books:", len(ventas_libros), "filas")
print(ventas_libros)
print("   -> La venta del ISBN 978-0-5 se queda, pero con Title y Author en NaN")

# 2. INNER JOIN de libros con ventas: solo los que coinciden en los dos
inner = pd.merge(df_books, df_sales, on='ISBN', how='inner')
print("\n2. INNER JOIN df_books + df_sales:", len(inner), "filas")
print("   -> Desaparecen la venta 978-0-5 (sin libro) y Hopscotch (sin ventas)")

# 3. DataFrame final: libros + inventario + ventas AGREGADAS por ISBN
#    Primero agregamos para no duplicar libros con varias ventas
ventas_por_isbn = (df_sales
    .assign(Ingresos=lambda x: x['Quantity'] * x['Price'])
    .groupby('ISBN')[['Quantity', 'Ingresos']]
    .sum()
    .reset_index()
)
df_final = (df_books
    .merge(df_inventario, on='ISBN', how='left')
    .merge(ventas_por_isbn, on='ISBN', how='left')
    # Los libros sin ventas quedan con NaN -> los ponemos a 0
    .fillna({'Quantity': 0, 'Ingresos': 0})
    .rename(columns={'Quantity': 'Unidades_Vendidas'})
    # Los NaN habían convertido los números a float: volvemos a int
    .astype({'Unidades_Vendidas': int, 'Ingresos': int})
)
print("\n3. DataFrame final:")
print(df_final)

# 4. Preguntas de negocio
mas_vendido = df_final.loc[df_final['Unidades_Vendidas'].idxmax(), 'Title']
mas_ingresos = df_final.loc[df_final['Ingresos'].idxmax(), 'Title']
sin_ventas = df_final[df_final['Unidades_Vendidas'] == 0]['Title'].tolist()
print("\n4. Libro con más unidades vendidas:", mas_vendido)
print("   Libro con más ingresos:", mas_ingresos)
print("   Libros sin ventas:", sin_ventas)
print("   Filas del DataFrame final:", len(df_final))
