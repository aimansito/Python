# 4. Filtrado booleano (3.6)

Es la misma idea que las máscaras de NumPy (`datos[datos > 20]`), pero aplicada a columnas de un DataFrame.

## 3.6.1 Condiciones simples

- Comparar una columna con un valor da una **Serie de True y False** (la *máscara*).
- Al meterla entre corchetes, solo quedan las filas que dan `True`.
- Operadores: `>`, `<`, `>=`, `<=`, `==`, `!=`.

```python
mascara = df_customers['Age'] > 30         # paso 1: Serie de True/False
df_customers[mascara]                      # paso 2: aplica el filtro

# Lo habitual: los dos pasos en una línea
df_customers[df_customers['Age'] > 30]
df_customers[df_customers['Income'] == 45000]
df_customers[df_customers['City'] != 'New York']
```

## 3.6.2 Condiciones múltiples: `&`, `|`, `~`

| Operador | Significado | Equivale en Python a | Ejemplo |
|---|---|---|---|
| `&` | AND: se cumplen las dos | `and` | `(df['Age'] > 30) & (df['City'] == 'Madrid')` |
| `\|` | OR: se cumple al menos una | `or` | `(df['Age'] < 25) \| (df['Income'] > 50000)` |
| `~` | NOT: niega la condición | `not` | `~(df['City'] == 'Madrid')` |

```python
df_customers[(df_customers['Age'] > 30) & (df_customers['Income'] > 40000)]
df_customers[(df_customers['Age'] < 30) | (df_customers['Income'] > 50000)]
df_customers[~(df_customers['City'] == 'New York')]

# Combinación: (mayores de 30 con ingresos altos) O de Chicago
df_customers[
    ((df_customers['Age'] > 30) & (df_customers['Income'] > 40000)) |
    (df_customers['City'] == 'Chicago')
]
```

### ¿Por qué no sirven `and` y `or`?
- `and` y `or` de Python necesitan **un único** True o False.
- Una Serie tiene muchos valores, así que lanza `ValueError: The truth value of a Series is ambiguous`.
- `&`, `|` y `~` comparan **elemento a elemento**, de forma vectorizada.

**Error común: olvidar los paréntesis.**
`&` tiene **más prioridad** que `>` y `==`, así que escribe siempre `(cond1) & (cond2)`.

## 3.6.3 Métodos de conveniencia

| Método | Para qué sirve | Equivale a |
|---|---|---|
| `.isin(lista)` | El valor está en una lista | `(col=='A') \| (col=='B') \| ...` |
| `.between(a, b)` | El valor está en `[a, b]`, **ambos incluidos** | `(col >= a) & (col <= b)` |
| `.str.contains(pat)` | El texto contiene el patrón (acepta regex) | — |
| `.str.startswith(s)` | El texto empieza por `s` | — |
| `.str.endswith(s)` | El texto termina por `s` | — |

```python
df_customers[df_customers['City'].isin(['New York', 'Los Angeles'])]
df_customers[df_customers['Age'].between(25, 35)]
df_customers[df_customers['Name'].str.contains('a', case=False)]   # sin distinguir mayúsculas
df_customers[df_customers['City'].str.startswith('N')]
df_customers[df_customers['City'].str.endswith('k')]
```

**Pro-Tip:** `.isin()` es mucho más rápido que encadenar varios `|`.

## 3.6.4 `.query()`: la sintaxis moderna

Recibe la condición como **texto**, así que se parece al lenguaje natural o a SQL.

```python
# Tradicional: repites el nombre del DataFrame y necesitas paréntesis
df_trad = df_customers[
    (df_customers['Age'] > 30) &
    (df_customers['City'] == 'New York') &
    (df_customers['Income'] > 40000)
]
# Con query: se lee de un vistazo
df_query = df_customers.query("Age > 30 and City == 'New York' and Income > 40000")
print(df_trad.equals(df_query))    # True
```

Tres ventajas de `.query()`:
1. Acepta **`and`, `or` y `not`**, sin paréntesis en cada condición.
2. Puedes usar **variables externas con `@`**.
3. Admite el operador **`in`** con listas.

```python
df_customers.query("Age > 30 and (City == 'New York' or City == 'Los Angeles')")

min_age = 30
df_customers.query("Age > @min_age")

ciudades_interes = ['New York', 'Los Angeles', 'Chicago']
df_customers.query("City in @ciudades_interes")

df_customers.query("Age > 25 and Age < 50 and Income > 35000 and City != 'Houston'")
```

### ¿Cuándo usar cada una?

| Situación | Usa | Por qué |
|---|---|---|
| Filtro simple | Cualquiera | Las dos valen igual |
| Varias condiciones | `.query()` | Es mucho más legible |
| Necesitas **reutilizar la máscara** | Tradicional | `.query()` no devuelve la máscara |
| Usas variables externas | `.query()` | Es cómodo con `@variable` |
| *Debugging* paso a paso | Tradicional | Puedes ver la máscara intermedia |
| Análisis exploratorio profesional | `.query()` | Es el estándar en la industria |

**Seguridad:** nunca metas en `.query()` texto que escriba el usuario (por ejemplo, desde una web). Podría inyectar código, igual que con la inyección SQL.
→ Valida la entrada y pasa los valores con `@variable`.

## Resultados del ejercicio sobre Ames (para comprobar)

| Filtro | Filas |
|---|---|
| `SalePrice > 200000` | 427 |
| `OverallQual >= 8` | 229 |
| `YearBuilt >= 2000` | 388 |
| `OverallQual >= 8` **y** `SalePrice > 200000` | 211 |
| `BldgType.isin(['1Fam','TwnhsE'])` | 1334 |
| `GrLivArea.between(1000, 2000)` | 1015 |
