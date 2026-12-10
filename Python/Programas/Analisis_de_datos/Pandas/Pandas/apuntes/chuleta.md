# ★ Chuleta de Pandas (repaso rápido)

```python
import pandas as pd
import numpy as np
```

## Crear e inspeccionar
```python
s  = pd.Series([8.5, 7.0], index=['Math', 'History'])
df = pd.DataFrame({'Name': ['Ana', 'Bob'], 'Age': [28, 34]})
df = pd.read_csv(url, sep=',', encoding='utf-8')   # read_excel / read_json / read_sql / read_parquet / read_html

df.head() ; df.info() ; df.describe()   # ritual HID
df.shape ; df.columns ; df.dtypes ; df.index
```

## Seleccionar
```python
df['col']                 # Serie
df[['a', 'b']]            # DataFrame
df.loc['C001':'C003', 'Age']   # etiquetas, el final SÍ entra
df.iloc[0:3, 1]                # posiciones, el final NO entra
df.loc['P005', 'Stock'] = 0    # modificar un valor
```

## Filtrar
```python
df[df['Age'] > 30]
df[(df['Age'] > 30) & (df['City'] == 'Madrid')]     # & | ~  con PARÉNTESIS
df[df['City'].isin(['A', 'B'])]
df[df['Age'].between(25, 35)]                       # ambos extremos incluidos
df[df['Name'].str.contains('a', case=False)]
df.query("Age > 30 and City in @lista")             # @ para variables externas
```

## Ordenar
```python
df.sort_values('Income', ascending=False)
df.sort_values(['City', 'Age'], ascending=[True, False]).reset_index(drop=True)
```

## Agrupar
```python
df.groupby('col')['x'].mean()                       # un valor por grupo
df.groupby('col').size()                            # nº de filas por grupo
df.groupby('col')['x'].agg(['count', 'mean', 'min', 'max'])
df.groupby('col').agg({'x': 'mean', 'y': ['sum', 'max']})
df.groupby('col')['x'].transform('mean')            # un valor POR FILA
serie.idxmax() ; df['col'].value_counts()
```

## Nulos y duplicados
```python
df.isnull().sum() ; df.isnull().mean() * 100        # nº y % de nulos
df.dropna() ; df.dropna(subset=['Age']) ; df.dropna(axis=1, thresh=500)
df['Age'] = df['Age'].fillna(df['Age'].median())    # numérica con outliers
df['Emb'] = df['Emb'].fillna(df['Emb'].mode()[0])   # categórica
df['Age'] = df['Age'].fillna(df.groupby('Pclass')['Age'].transform('median'))
df.duplicated().sum() ; df.drop_duplicates(subset=['id'], keep='last')
```

## Nuevas columnas
```python
df['m'] = df['Income'] / 12                                         # directa
df = df.assign(m=lambda x: x['Income'] / 12)                        # copia, encadenable
df.loc[df['Income'] > 50000, 'seg'] = 'Premium'                     # condicional
df['cat'] = np.where(df['Income'] > 40000, 'Premium', 'Estándar')   # if/else vectorizado
df['tramo'] = pd.cut(df['Age'], bins=[0, 18, 60, 120], labels=['Joven', 'Adulto', 'Senior'])
df['x'] = df['Fare'].apply(mi_funcion)          # un valor cada vez
df['y'] = df.apply(mi_funcion_fila, axis=1)     # fila entera (lento)
df['Sex'].map({'male': 'H', 'female': 'M'})
```

## Texto (`.str`)
```python
s.str.upper() / .lower() / .strip() / .len()
s.str.replace('a', 'b') ; s.str.split(',').str[0]
s.str.extract(r', ([A-Za-z]+)\.')        # grupo de captura ()
```

## Combinar
```python
pd.concat([df1, df2], ignore_index=True)     # filas (axis=0)
pd.concat([df1, df2], axis=1)                # columnas
pd.merge(a, b, on='id', how='left')          # inner | left | right | outer
```

## Method chaining y exportar
```python
res = (df
    .query("Age >= 18")
    .pipe(mi_funcion, param=5)
    .assign(nueva=lambda x: x['a'] * 2)
    .groupby('grupo')['nueva'].mean()
    .sort_values(ascending=False)
    .round(2)
)
df.to_csv('f.csv', index=False, sep=';') ; df.to_excel('f.xlsx', index=False)
df.to_json('f.json', orient='records', indent=2) ; df.to_dict('records')
```

## ⚠ Errores típicos
1. `df.shape()` → **mal**. Es un atributo, no un método: escribe `df.shape`.
2. `df.info` sin paréntesis → no lo ejecuta, solo muestra el método. Escribe `df.info()`.
3. `cond1 & cond2` sin paréntesis → resultado incorrecto o error.
4. `and` / `or` con Series → `ValueError: truth value ... ambiguous`.
5. `df.loc[0]` con un índice que no es numérico → `KeyError`. Usa `iloc`.
6. Olvidar reasignar: `df.sort_values('x')` solo no cambia `df`.
7. `fillna(..., inplace=True)` sobre `df['col']` → en pandas 3 no modifica `df`.
8. Hacer merge sin agregar antes → filas duplicadas.
9. Columna numérica leída como `object` → revisa `.dtypes`.
10. Usar `;` al final de las líneas: no da error, pero en Python no se usa.
