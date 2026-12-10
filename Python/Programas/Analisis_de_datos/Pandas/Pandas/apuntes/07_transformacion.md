# 7. Transformación de datos (3.10)

Transformar significa:
- Crear **columnas derivadas**.
- Modificar valores existentes.
- Cambiar la estructura de los datos.

En ML a esto se le llama *feature engineering*.

## 3.10.1 Tres formas de crear columnas

### Enfoque 1: asignación directa (la estándar)
Modifica el DataFrame **en el sitio**. Es la mejor para explorar rápido.
```python
df_customers['monthly_income'] = df_customers['Income'] / 12
df_customers['is_senior'] = df_customers['Age'] >= 60
```

### Enfoque 2: `.assign()` (moderno, para *chaining*)
- **Devuelve una copia** y no toca el original.
- Se usa con `lambda x:`, donde `x` es el DataFrame en ese punto de la cadena.
- Por eso puedes usar columnas **recién creadas** en la misma llamada.
```python
df_enriquecido = df_customers.assign(
    monthly_income=lambda x: x['Income'] / 12,
    is_senior=lambda x: x['Age'] >= 60,
    income_category=lambda x: pd.cut(x['Income'],
                                     bins=[0, 30000, 50000, 100000],
                                     labels=['Low', 'Medium', 'High'])
)
```

Dos herramientas auxiliares:
- **`pd.cut(serie, bins, labels)`:** convierte números en **intervalos con nombre**. `(0, 30000]` → 'Low'. El intervalo es abierto por la izquierda y cerrado por la derecha.
- **`np.where(condición, valor_si_true, valor_si_false)`:** es el `if/else` vectorizado. Evita usar `.apply()`.

```python
resultado = (df_customers
    .query("Age >= 18")
    .assign(
        monthly_income=lambda x: x['Income'] / 12,
        categoria=lambda x: np.where(x['Income'] > 40000, 'Premium', 'Estándar')
    )
    .groupby('categoria')['monthly_income']
    .mean()
)
# Estándar 2500.00 | Premium 4041.67
```

### Enfoque 3: asignación condicional con `.loc[]`
Es la más clara cuando hay **3 o más segmentos**: cada regla va en su línea.
```python
df_customers['segment'] = 'No definido'
df_customers.loc[df_customers['Income'] < 30000, 'segment'] = 'Economy'
df_customers.loc[df_customers['Income'].between(30000, 50000), 'segment'] = 'Medium'
df_customers.loc[df_customers['Income'] > 50000, 'segment'] = 'Premium'
```

### ¿Cuál uso?

| Método | Úsalo cuando… | Ventaja |
|---|---|---|
| `df['col'] = ...` | Análisis rápido, script simple | Simple y directo |
| `.assign()` | *Method chaining*, código funcional | No modifica el original y se puede encadenar |
| `.loc[cond, 'col'] = ...` | Condiciones complejas por filas | Control fila a fila |

En pipelines de producción se prefiere `.assign()`, porque es más fácil de rastrear y testear.

### Varios segmentos sin `apply`: `np.select`
No sale en el temario, pero es útil para el `if/elif/else` vectorizado:
```python
condiciones = [df['Income'] < 30000, df['Income'] <= 50000]
valores     = ['Economy', 'Medium']
df['segment'] = np.select(condiciones, valores, default='Premium')
```

## 3.10.3 Funciones propias con `.apply()`

- **Sobre una Serie:** la función recibe **un valor** cada vez.
- **Sobre un DataFrame con `axis=1`:** la función recibe **la fila entera** como Serie y puede combinar columnas.

```python
def classify_fare(fare):
    if pd.isna(fare):  return 'Unknown'
    elif fare < 10:    return 'Economy'
    elif fare < 30:    return 'Standard'
    else:              return 'Premium'

df_titanic['Fare_Class'] = df_titanic['Fare'].apply(classify_fare)

def calculate_score(row):            # row = una fila (Serie con todas las columnas)
    score = 0
    if row['Pclass'] == 1:      score += 3
    if row['Sex'] == 'female':  score += 2
    if row['Age'] < 18:         score += 1
    return score

df_titanic['Priority_Score'] = df_titanic.apply(calculate_score, axis=1)
```

**Aviso:** `.apply()` es **lento** con millones de filas, porque ejecuta Python fila a fila.
- Usa operaciones vectorizadas siempre que puedas: `np.where`, `np.select`, aritmética de columnas.
- Guarda `.apply()` para lógica que **no se puede vectorizar**, como llamar a una API o parsear texto complejo.

`calculate_score` sin `apply` (los `True` y `False` cuentan como 1 y 0):
```python
df_titanic['Priority_Score'] = (np.where(df_titanic['Pclass'] == 1, 3, 0)
                              + np.where(df_titanic['Sex'] == 'female', 2, 0)
                              + np.where(df_titanic['Age'] < 18, 1, 0))
```

## 3.10.4 Operaciones con texto: el accesor `.str`

Aplica métodos de cadena a **toda la columna**, sin bucles.

| Operación | Método | Ejemplo |
|---|---|---|
| Mayúsculas / minúsculas | `.str.upper()`, `.str.lower()`, `.str.capitalize()` | `s.str.upper()` |
| Quitar espacios | `.str.strip()` | `s.str.strip()` |
| Buscar un patrón | `.str.contains(pat)` | `s.str.contains(r'Mr\.')` |
| Extraer con regex | `.str.extract(pat)` | `s.str.extract(r', (\w+)\.')` |
| Reemplazar | `.str.replace(pat, repl)` | `s.str.replace('old', 'new')` |
| Longitud | `.str.len()` | `s.str.len()` |
| Dividir | `.str.split(sep)` | `s.str.split(',').str[0]` |

**`.map(diccionario)` frente a `.str.replace()`:**
- `.map()` es **más seguro** para traducir categorías.
- `replace('male', 'hombre')` también convierte "female" en "fe**hombre**".
- Ojo: con `.map()`, los valores que no están en el diccionario se quedan como `NaN`.

### Regex básico

| Símbolo | Significado | Ejemplo |
|---|---|---|
| `.` | Cualquier carácter | `a.b` → "aab", "a3b" |
| `\d` | Dígito | `\d{3}` → "123" |
| `\w` | Letra, dígito o `_` | `\w+` → "hola" |
| `[abc]` | Uno de esos caracteres | `[aeiou]` → vocales |
| `[A-Z]` | Rango | `[A-Za-z]` → cualquier letra |
| `+` | Uno o más | `\d+` → "42" |
| `*` | Cero o más | `\w*` → "", "abc" |
| `()` | **Grupo de captura** (lo que devuelve `extract`) | `(\d+)` |
| `\.` | Punto **literal** | `Mr\.` → "Mr." |

```python
df_titanic['Sex'].str.upper()
df_titanic['Title'] = df_titanic['Name'].str.extract(r', ([A-Za-z]+)\.')   # "Braund, Mr. Owen" -> "Mr"
tiene_mr = df_titanic['Name'].str.contains(r'Mr\.', na=False)
df_titanic['Sex_ES'] = df_titanic['Sex'].map({'male': 'hombre', 'female': 'mujer'})
df_titanic['Name_Length'] = df_titanic['Name'].str.len()
df_titanic['Apellido'] = df_titanic['Name'].str.split(',').str[0]
```

Ejemplo: normalizar `"ref-002-fr "` a `"REF-002-FR"` → `s.str.strip().str.upper()`.

## Ejercicio clave: feature engineering con el Titanic
```python
df['Family_Size']  = df['SibSp'] + df['Parch'] + 1
df['Is_Alone']     = (df['Family_Size'] == 1).astype(int)
df['Title']        = df['Name'].str.extract(r', ([A-Za-z]+)\.')
df['Title_Simple'] = np.where(df['Title'].isin(['Mr', 'Mrs', 'Miss', 'Master']), df['Title'], 'Other')
df['Fare_Category'] = pd.cut(df['Fare'], bins=[-1, 8, 15, 31, 600],
                             labels=['Muy_Baja', 'Baja', 'Media', 'Alta'])
df['Title_Simple'].value_counts()   # cuenta cuántas veces aparece cada valor
```
