# 9. Method chaining y exportación (3.12 – 3.13)

## 3.12.1 El problema del código "paso a paso"

```python
df_temp1 = df_titanic[df_titanic['Age'].notna()]
df_temp2 = df_temp1[df_temp1['Age'] >= 18]
df_temp3 = df_temp2.groupby('Pclass')['Fare'].mean()
resultado_final = df_temp3.sort_values(ascending=False)
```

Funciona, pero tiene problemas:
- Cuesta leerlo.
- Llena el código de variables que no se vuelven a usar.
- Complica cualquier cambio posterior.

## 3.12.2 Solución 1: method chaining básico

Cada operación se aplica directamente sobre el resultado de la anterior, todo **dentro de unos paréntesis**.
- Los paréntesis permiten partir la cadena en varias líneas sin poner `\` al final de cada una.
- Se lee como una receta: "toma el Titanic, quita los nulos, filtra los adultos, agrupa, haz la media, ordena".

```python
resultado = (df_titanic
    .dropna(subset=['Age'])                 # paso 1: quitar nulos de Age
    .loc[lambda x: x['Age'] >= 18]          # paso 2: solo adultos
    .groupby('Pclass')['Fare']              # paso 3: agrupar por clase
    .mean()                                 # paso 4: media
    .sort_values(ascending=False)           # paso 5: ordenar
)
# Pclass 1: 86.5741 | 2: 20.7828 | 3: 11.0564
```

`.loc[lambda x: ...]`: la `x` es el DataFrame **en ese punto de la cadena**. Así puedes filtrar sin volver a nombrarlo.

## 3.12.3 Solución 2: con `.query()` dentro de la cadena

```python
clean_result = (df_titanic
    .query("Age.notna() and Age >= 18")
    .groupby('Pclass')['Fare']
    .mean()
    .sort_values(ascending=False)
)

complex_analysis = (df_titanic
    .query("Age.notna() and Fare > 0")
    .assign(
        Age_Group=lambda x: pd.cut(x['Age'], bins=[0, 18, 50, 100],
                                   labels=['Minor', 'Adult', 'Senior']),
        Survived_Text=lambda x: x['Survived'].map({0: 'No', 1: 'Yes'})
    )
    .groupby(['Age_Group', 'Pclass'], observed=True)    # observed=True: solo los grupos que existen
    .agg({'Survived': 'mean', 'Fare': ['mean', 'median']})
    .round(2)
)
```

## 3.12.4 `.pipe()`: transformaciones reutilizables

`.pipe(funcion)` mete **una función tuya** en la cadena:
- La función recibe el DataFrame del paso anterior.
- Lo transforma.
- Devuelve el resultado, que pasa al siguiente paso.

Ventajas: nombres descriptivos, funciones **reutilizables** y **fáciles de testear** por separado.

```python
def clean_basic_data(df):
    return df.dropna(subset=['Age', 'Fare', 'Embarked'])

def add_demographic_features(df):
    df_copy = df.copy()                     # no modificar el que llega
    df_copy['Is_Adult'] = df_copy['Age'] >= 18
    df_copy['Family_Size'] = df_copy['SibSp'] + df_copy['Parch'] + 1
    df_copy['Is_Alone'] = df_copy['Family_Size'] == 1
    return df_copy

def filter_paying_passengers(df, min_fare=0):
    return df[df['Fare'] > min_fare]

df_procesado = (df_titanic
    .pipe(clean_basic_data)
    .pipe(add_demographic_features)
    .pipe(filter_paying_passengers, min_fare=5)       # los argumentos extra van detrás
    .assign(Fare_Category=lambda x: pd.cut(x['Fare'],
                                           bins=[0, 10, 30, 100, 1000],
                                           labels=['Economy', 'Standard', 'High', 'Premium']))
)
```

### Caso práctico completo
```python
top_supervivencia = (df_titanic
    .pipe(preparar_titanic)
    .groupby(['Age_Group', 'Pclass', 'Sex'], observed=True)['Survived']
    .mean()
    .sort_values(ascending=False)
    .head(10)
    .mul(100)          # multiplicar por 100 (para porcentaje)
    .round(1)
)
```

## 3.12.6 Cuándo usar method chaining

**Úsalo cuando:**
- Haces análisis exploratorio en notebooks.
- La secuencia es lineal: A → B → C.
- Quieres código que se explique solo.
- Trabajas en equipo, porque facilita las revisiones de código.

**Busca otra opción cuando:**
- Necesitas ver resultados intermedios (*debugging*).
- La lógica es muy compleja (mejor dividirla en funciones).
- Hay efectos secundarios.
- La cadena pasa de unas 10 operaciones.

**Regla práctica:** si la cadena pasa de 5-7 operaciones, saca bloques a funciones con `.pipe()`.

**Aviso:** no abuses. **La legibilidad importa más que la "elegancia".**

### Los "niveles"
- **Nivel 1:** paso a paso con variables temporales. Sirve para aprender y depurar.
- **Nivel 2:** cadena.
- **Nivel 3:** `.pipe()` con funciones con nombre, p. ej. `filtrar_adultos_activos`. El nombre explica la **intención** de negocio y se puede testear.

---

## 3.13 Exportación de datos

La sintaxis es la misma que al cargar, pero con `to_`.

| Parámetro | Para qué |
|---|---|
| `index=False` | No escribir el índice como columna |
| `sep` | Separador (`;` es habitual en Europa) |
| `encoding` | Codificación |

```python
df_export = df_titanic[['Name', 'Sex', 'Age', 'Survived']].head(100)

df_export.to_csv('titanic_export.csv', index=False)
df_export.to_csv('titanic_custom.csv', index=False, sep=';',
                 encoding='utf-8', columns=['Name', 'Age'])   # solo esas columnas
df_export.to_excel('titanic_export.xlsx', index=False, sheet_name='Pasajeros')   # necesita openpyxl
df_export.to_json('titanic_export.json', orient='records', indent=2)
dict_export = df_export.to_dict('records')     # lista de diccionarios, uno por fila
```

**Pro-Tip, qué formato elegir:**
- **Excel:** para usuarios no técnicos.
- **CSV o Parquet:** para programadores o para guardar datos de forma eficiente.
- **JSON:** para APIs web.
- **Pickle (`to_pickle`):** para un DataFrame grande que vuelve a leer **solo Python** y en el mismo proyecto. Es muy rápido y conserva los tipos exactos, pero no es compatible con otras herramientas.
