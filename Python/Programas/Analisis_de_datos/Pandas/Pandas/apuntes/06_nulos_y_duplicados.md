# 6. Valores faltantes y duplicados (3.9)

## Valores nulos (`NaN`, *Not a Number*)

Por qué importan:
- Provocan errores en los cálculos.
- Indican problemas en la recogida de datos.
- Hay que tratarlos antes de entrenar un modelo de ML.

### Diagnóstico

| Expresión | Qué devuelve |
|---|---|
| `df.isnull().sum()` | Nº de nulos **por columna** |
| `(df.isnull().sum() / len(df)) * 100` | **Porcentaje** de nulos por columna |
| `df[df['col'].isnull()]` | Filas donde esa columna es nula |
| `df.isnull().sum().sum()` | Total de nulos en todo el DataFrame |

`isna()` es lo mismo que `isnull()`. Lo contrario es `notna()` / `notnull()`.

**Pro-Tip:** calcula siempre el **porcentaje**, no solo el número.
- 5 % de nulos: puedes eliminar esas filas.
- 50 % de nulos: necesitas otra estrategia (imputar o eliminar la columna).

En el Titanic:
- `Age`: 177 nulos (19,9 %).
- `Cabin`: 687 nulos (77,1 %).
- `Embarked`: 2 nulos (0,2 %).

## 3.9.1 Eliminar nulos con `dropna()`

| Llamada | Qué hace |
|---|---|
| `df.dropna()` | Elimina las filas con **cualquier** nulo |
| `df.dropna(subset=['col'])` | Elimina solo las filas con nulo **en esa columna** |
| `df.dropna(axis=1, thresh=N)` | Elimina las **columnas** con menos de N valores no nulos |

```python
df_titanic.dropna()                       # ¡cuidado! en el Titanic solo quedan 183 filas
df_titanic.dropna(subset=['Age'])
df_titanic.dropna(axis=1, thresh=500)     # elimina Cabin (solo 204 valores no nulos)
```

Cuándo tiene sentido eliminar:
- El porcentaje es pequeño (< 5 %).
- La columna está casi vacía (> 50 % de nulos).

**Nunca elimines nulos sin entender antes por qué están ahí.**

## 3.9.2 Imputar: rellenar los nulos

| Estrategia | Cuándo usarla | Código |
|---|---|---|
| **Mediana** | Numéricas **con outliers** (más robusta) | `.fillna(df['col'].median())` |
| **Media** | Numéricas simétricas, sin outliers | `.fillna(df['col'].mean())` |
| **Moda** | **Categóricas**: el valor más frecuente | `.fillna(df['col'].mode()[0])` |
| **Constante** | Cuando "Desconocido" o 0 tienen sentido | `.fillna('Desconocido')` |
| `.ffill()` / `.bfill()` | Series temporales: copia el valor anterior o el siguiente | `.ffill()` |

`mode()` devuelve una **Serie**, porque puede haber empates. Por eso lleva `[0]`.

```python
# Trabaja siempre sobre una COPIA
df_imputed = df_titanic.copy()
df_imputed['Cabin'] = df_imputed['Cabin'].fillna('Unknown')

age_median = df_titanic['Age'].median()
df_imputed['Age'] = df_imputed['Age'].fillna(age_median)

embarked_mode = df_titanic['Embarked'].mode()[0]
df_imputed['Embarked'] = df_imputed['Embarked'].fillna(embarked_mode)
```

### Imputación por grupo (mediana de la edad según la clase)
Se combinan `groupby` y `transform`:
```python
df['Age'] = df['Age'].fillna(df.groupby('Pclass')['Age'].transform('median'))
```
Es mejor que la mediana global: en 1.ª clase la gente era mayor (mediana 37) que en 3.ª (mediana 24).

**Pandas 3:** `df['col'].fillna(x, inplace=True)` **ya no modifica `df`** (Copy-on-Write). Reasigna siempre: `df['col'] = df['col'].fillna(x)`.

**Ética:** imputar edad, género o ingresos en sistemas que toman decisiones (créditos, seguros, empleo) puede perpetuar sesgos. **Documenta tus decisiones.**

## 3.9.3 Duplicados

Una fila duplicada es idéntica a otra en todas sus columnas, o en las columnas clave. Suelen venir de:
- Errores de carga.
- Joins mal hechos.
- Eventos registrados dos veces.

| Operación | Qué hace |
|---|---|
| `df.duplicated().sum()` | Nº de filas duplicadas |
| `df.duplicated(subset=['col1','col2'])` | Duplicados solo en esas columnas |
| `df.drop_duplicates()` | Elimina las filas completamente duplicadas |
| `df.drop_duplicates(subset=['col'])` | Elimina las filas con un valor repetido en esa columna |
| `df.drop_duplicates(keep='last')` | Se queda con la **última** aparición (por defecto, la primera) |

```python
print(df_titanic.duplicated().sum())                             # 0 en el Titanic
df_limpio = df_titanic.drop_duplicates()
df_limpio = df_titanic.drop_duplicates(subset=['PassengerId'])
```

**Orden en un pipeline:** primero **combinar** fuentes → **quitar duplicados** → **imputar**.
Si imputas antes, los duplicados inflan las medias y modas que usas para rellenar.
