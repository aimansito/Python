# 3. Selección de datos (3.5)

## 3.5.1 Selección de columnas

| Sintaxis | Devuelve | Cuándo usarla |
|---|---|---|
| `df['col']` | **Serie** | Una columna. Es la forma recomendada |
| `df[['col1', 'col2']]` | **DataFrame** | Varias columnas (fíjate en los **corchetes dobles**) |
| `df.col` | Serie | Rápida, pero desaconsejada |

```python
df_customers['Age']                  # Serie
df_customers[['Name', 'Income']]     # DataFrame de 2 columnas
df_customers.Age                     # Serie (notación de punto, desaconsejada)
```

**Importante:** usa siempre `df['Columna']`. La notación de punto falla en estos casos:
- Nombres con espacios o guiones.
- Nombres que coinciden con métodos de Pandas. Por ejemplo, `df.count` es el método, no la columna `count`.

**Truco:** con `[[ ]]` siempre te devuelve un DataFrame, aunque pidas una sola columna: `df[['Age']]`.

---

## 3.5.2 `.loc` y `.iloc`

| Método | Selecciona por | Extremo superior del rango | Ejemplo |
|---|---|---|---|
| `.loc[filas, cols]` | **Etiquetas** (nombres) | **Inclusivo** | `df.loc['C001':'C003', 'Age']` |
| `.iloc[filas, cols]` | **Posiciones** (0, 1, 2…) | **Exclusivo**, como en Python | `df.iloc[0:3, 1]` |

```python
df_customers.index = ['C001', 'C002', 'C003', 'C004']

# .loc: por etiqueta, el rango INCLUYE el final
df_customers.loc['C001']                               # fila C001 entera (Serie)
df_customers.loc['C001':'C003', ['Name', 'Income']]    # llega hasta C003 incluido

# .iloc: por posición, el rango EXCLUYE el final
df_customers.iloc[0]                                   # primera fila (= 'C001')
df_customers.iloc[0:3, [0, 3]]                         # filas 0, 1 y 2 (la 3 no)
```

### Regla para recordarlo
- **loc** = **l**abel (etiqueta) → inclusivo.
- **iloc** = **i**nteger (posición) → exclusivo.

### Qué tipo devuelve
- `df.loc['P003', 'Price']`: un **valor suelto** (escalar, p. ej. `float`).
- `df.loc['P003']`: una **Serie** (la fila).
- `df.loc[:, 'Price']`: una **Serie** (la columna).
- `df.loc['P002':'P004']`: un **DataFrame**.
- `df.iloc[:3, :2]`: un **DataFrame** de 3 × 2.

### Modificar un valor
```python
df_inventory.loc['P005', 'Stock'] = 0     # cambia el stock del producto P005
```

**Error común:** `df.loc[0]` busca la fila cuya **etiqueta** es 0, no la primera fila.
- Con el índice numérico por defecto coincide, pero con otro índice da `KeyError`.
- Si quieres seleccionar por posición, usa `.iloc`.

### Pregunta típica
En un DataFrame con índice de fechas:
- `df.iloc[0]` → la primera fila.
- `df.loc[0]` → `KeyError`, porque no existe ninguna fecha con etiqueta 0.
