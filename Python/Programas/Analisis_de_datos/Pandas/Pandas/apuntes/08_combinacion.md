# 8. Combinación de DataFrames (3.11)

En proyectos reales, los datos están repartidos en varias tablas.

## 3.11.1 Concatenar: `pd.concat()`

Concatenar es **apilar** DataFrames.

| Parámetro | Qué hace | Cuándo |
|---|---|---|
| `axis=0` (por defecto) | Apila **filas**, una tabla debajo de otra | Mismas columnas, más registros |
| `axis=1` | Apila **columnas**, una tabla al lado de otra | Mismas filas, más variables |
| `ignore_index=True` | Reinicia el índice a 0, 1, 2… | Al apilar filas |

```python
df1 = pd.DataFrame({'ID': [1, 2, 3], 'Name': ['Alice', 'Bob', 'Carol']})
df2 = pd.DataFrame({'ID': [4, 5, 6], 'Name': ['David', 'Emma', 'Frank']})
df_info = pd.DataFrame({'Age': [28, 34, 25], 'City': ['New York', 'Los Angeles', 'Chicago']})

pd.concat([df1, df2], axis=0, ignore_index=True)   # 6 filas, 2 columnas
pd.concat([df1, df_info], axis=1)                  # 3 filas, 4 columnas
```

Recibe una **lista** de DataFrames: `pd.concat([a, b])`, no `pd.concat(a, b)`.

**Aviso:** al concatenar en horizontal, los DataFrames deben tener **el mismo número de filas y el mismo índice**. Si no, aparecen `NaN`.

## 3.11.2 Merge: los JOIN de SQL

Combina dos DataFrames por una **columna clave común** (`on=`). El parámetro `how` decide qué filas se quedan cuando no hay coincidencia.

| `how` | Filas que se quedan | Uso típico |
|---|---|---|
| `'inner'` (por defecto) | Solo las que **coinciden en ambos** | Intersección estricta |
| `'left'` | **Todas las del izquierdo** + las coincidencias del derecho | Enriquecer la tabla maestra sin perder registros (**la más habitual**) |
| `'right'` | Todas las del derecho + las coincidencias | Poco habitual: es lo mismo que invertir el orden y usar left |
| `'outer'` | **Todas las de ambos** | Detectar registros huérfanos en cualquiera de los dos lados |

```python
df_customers = pd.DataFrame({
    'CustomerID': [1, 2, 3, 4],
    'Name': ['Alice', 'Bob', 'Carol', 'David']
})
df_orders = pd.DataFrame({
    'OrderID': [101, 102, 103, 104],
    'CustomerID': [1, 1, 2, 5],     # el CustomerID 5 no existe en df_customers
    'Amount': [250, 400, 150, 300]
})

df_inner = pd.merge(df_customers, df_orders, on='CustomerID', how='inner')  # 3 filas
df_left  = pd.merge(df_customers, df_orders, on='CustomerID', how='left')   # 5 filas
df_outer = pd.merge(df_customers, df_orders, on='CustomerID', how='outer')  # 6 filas
```

Resultados:
- **inner:**
  - Quedan Alice (2 pedidos) y Bob (1 pedido) → 3 filas.
  - Carol y David no tienen pedidos, y el pedido del cliente 5 no tiene cliente: los tres desaparecen.
- **left:**
  - Están todos los clientes. Carol y David aparecen con `NaN` en `OrderID` y `Amount`.
  - Las columnas de números con `NaN` pasan a ser **`float`**: `101` se convierte en `101.0`.
- **outer:**
  - Además de lo anterior, aparece el pedido 104 del cliente 5, con `Name` en `NaN`.

Si un cliente tiene varios pedidos, se **repite una vez por pedido** (relación 1 a N).

### Otros parámetros útiles
- `left_on='id_cliente', right_on='CustomerID'`: cuando la clave se llama distinto en cada tabla.
- `indicator=True`: añade la columna `_merge` (`both`, `left_only` o `right_only`). Sirve para ver de dónde viene cada fila.
- `suffixes=('_x', '_y')`: sufijos para columnas que se llaman igual en las dos tablas.

### Clientes **sin ningún pedido**
Se hace un left join y se filtran los nulos:
```python
sin_pedidos = df_left[df_left['OrderID'].isna()]
```

**Ejemplo de pregunta:** `customers` tiene 100 filas, `orders` tiene 500 e `inner` da 320. ¿Qué pasa?
→ Hay pedidos cuyo cliente no existe (registros huérfanos), porque se perdieron 180 pedidos.

## Ejercicio clave: la librería
Base = `df_books`. Se enriquece con `df_inventario` (left) y con las ventas **agregadas por ISBN** (left).
```python
ventas_por_isbn = (df_sales
    .assign(Ingresos=lambda x: x['Quantity'] * x['Price'])
    .groupby('ISBN')[['Quantity', 'Ingresos']].sum()
    .reset_index())

df_final = (df_books
    .merge(df_inventario, on='ISBN', how='left')
    .merge(ventas_por_isbn, on='ISBN', how='left')
    .fillna({'Quantity': 0, 'Ingresos': 0}))
# 4 filas. Hopscotch (978-0-4) aparece con 0 ventas.
```
**Agrega antes de hacer merge.** Si haces merge directamente con las ventas, un libro con 2 ventas sale 2 veces.
