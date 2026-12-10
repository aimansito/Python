# 1. Series y DataFrames (3.1 – 3.3)

## Qué es Pandas
- Biblioteca de código abierto para **manipular y analizar datos tabulares**.
- Está construida **sobre NumPy**, así que hereda su velocidad y la vectorización.
- Tiene dos estructuras: **`Series`** (1D, una columna) y **`DataFrame`** (2D, una tabla).
- En Data Science, el 70-80 % del tiempo se dedica a manipular y limpiar datos, y para eso se usa Pandas.
- Libro de referencia: *Python for Data Analysis*, de Wes McKinney (el creador de Pandas).

```python
import pandas as pd      # alias universal: pd
import numpy as np       # se usa casi siempre junto a Pandas
```

## ¿Pandas o Excel? (3.2)

| Pandas | Excel |
|---|---|
| Millones de filas sin ralentizarse | Edición manual rápida |
| Automatiza tareas con código (**reproducible**) | Compartir con usuarios no técnicos |
| Se integra con ML, visualización y estadística | Tablas dinámicas visuales |
| Procesa varios archivos a la vez | Datasets pequeños (< 100k filas) |
| Trabaja con APIs y bases de datos | |

> Donde Excel acaba, Pandas empieza.

---

## 3.3.1 La `Series`: una columna con identidad

Una Serie tiene **valores** (un array de NumPy) más un **índice** (las etiquetas).
NumPy tiene posiciones numéricas; la Serie tiene etiquetas.

```python
grades_list = [8.5, 7.0, 9.2, 6.5]
grades_series = pd.Series(grades_list)              # índice automático 0,1,2,3

subjects = ['Math', 'History', 'Physics', 'Literature']
grades_series_idx = pd.Series(grades_list, index=subjects)   # índice con etiquetas
grades_series_idx['Physics']                        # acceso por nombre -> 9.2
```

### Atributos de una Serie

| Atributo | Devuelve | Para qué sirve |
|---|---|---|
| `.values` | `ndarray` | Array de NumPy por debajo |
| `.index` | `Index` | Etiquetas |
| `.name` | `str` | Nombre (es la cabecera de la columna en un DataFrame) |
| `.size` | `int` | Nº de elementos |
| `.shape` | `tuple` | `(n,)` |
| `.dtype` | `dtype` | Tipo de los valores |

**Pro-Tip:** da nombres descriptivos a tus Series con `.name`.

### Operaciones vectorizadas (sin bucles)

```python
grades_series_idx + 1        # suma 1 a todas las notas
grades_series_idx * 1.1      # multiplica todas por 1.1
```

| Método | Qué calcula |
|---|---|
| `.mean()` | Media |
| `.median()` | Mediana (valor central) |
| `.std()` | Desviación estándar |
| `.max()` / `.min()` | Máximo y mínimo |
| `.sum()` | Suma total |
| `.count()` | Nº de valores **no nulos** |

---

## 3.3.2 El `DataFrame`: una tabla

- Un DataFrame es una **colección de Series que comparten el mismo índice**. Cada Serie es una columna.
- Cada columna puede tener un tipo distinto, igual que una tabla de base de datos.
- La forma más habitual de crearlo es desde un **diccionario**: las claves son los nombres de las columnas y los valores son listas.

```python
customer_data = {
    'Name':   ['Alice', 'Bob', 'Carol', 'David'],
    'Age':    [28, 34, 25, 45],
    'City':   ['New York', 'Los Angeles', 'Chicago', 'Houston'],
    'Income': [32000, 45000, 28000, 52000]
}
df_customers = pd.DataFrame(customer_data)
```

> Analogía: si las Series son **listas mejoradas**, los DataFrames son **diccionarios de listas mejorados**.

### Atributos de estructura

| Atributo | Devuelve | Qué es |
|---|---|---|
| `.shape` | `tuple` | `(filas, columnas)`, **sin paréntesis al usarlo** (no es un método) |
| `.columns` | `Index` | Nombres de las columnas |
| `.index` | `Index` | Etiquetas de las filas |
| `.dtypes` | `Series` | Tipo de cada columna |
| `.values` | `ndarray` | Array 2D de NumPy |

**Error común:** una columna numérica se lee como texto (`object`) porque alguna celda tiene `" "`, `"-"` o `"N/A"`. Las estadísticas fallan sin avisar.
→ Revisa **siempre** `.dtypes` o `.info()` justo después de cargar.

### Métodos de inspección

| Método | Devuelve | Cuándo usarlo |
|---|---|---|
| `.head(n)` / `.tail(n)` | Primeras o últimas n filas (por defecto 5) | Primer vistazo |
| `.info()` | Tipos, nº de no nulos y memoria | Diagnosticar la estructura y los nulos |
| `.describe()` | count, mean, std, min, 25 %, 50 %, 75 %, max | Ver distribuciones y outliers |
| `.shape` | `(filas, columnas)` | Comprobar dimensiones |

### ⭐ Ritual HID: **H**ead → **I**nfo → **D**escribe

Hazlo cada vez que abras un dataset nuevo, en este orden:
1. **`head()`**: ves los datos con tus ojos (intuición visual).
2. **`info()`**: diagnóstico técnico de tipos y nulos.
3. **`describe()`**: patrones estadísticos.

```python
df_customers.head(2)
df_customers.info()        # ojo: info() ya imprime, no hace falta print()
df_customers.describe()    # solo resume las columnas numéricas
```

Tipos de dato que verás:
- `int64`: enteros.
- `float64`: decimales.
- `object`: texto. En pandas 3 el texto aparece como `str`.
- `bool`: verdadero o falso.
- `datetime64`: fechas.
