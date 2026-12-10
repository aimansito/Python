# 5. Ordenación y GroupBy (3.7 – 3.8)

## 3.7 Ordenación: `sort_values()`

```python
df_customers.sort_values('Age')                          # ascendente (por defecto)
df_customers.sort_values('Income', ascending=False)      # descendente

# Multicolumna: City ascendente y, dentro de cada ciudad, Age descendente
df_customers.sort_values(['City', 'Age'], ascending=[True, False])

# Reiniciar el índice tras ordenar
df_ordenado = df_customers.sort_values('Age').reset_index(drop=True)
```

- La ordenación multicolumna equivale a `ORDER BY ciudad ASC, edad DESC` en SQL.
- `reset_index(drop=True)`: tras ordenar, el índice se queda desordenado. Así vuelve a ser 0, 1, 2…
  - Con `drop=False`, el índice viejo **se convierte en una columna**. Sirve si quieres guardar el orden o el ID original, por ejemplo la posición antes del ranking.
- Para ordenar una **Serie**, como el resultado de un groupby, no hace falta indicar columna: `serie.sort_values(ascending=False)`.

**Aviso:** `sort_values()` **no modifica** el original. Tienes que reasignar: `df = df.sort_values('col')`.
Evita `inplace=True`, por tres motivos:
- No ahorra memoria.
- Rompe el *method chaining*.
- Está marcado para eliminarse.

---

## 3.8 GroupBy: agrupar y resumir

Es el equivalente a las **tablas dinámicas de Excel**, o a `GROUP BY` en SQL. Responde preguntas como:
- ¿Cuál es la venta media por región?
- ¿Cuántos clientes hay en cada grupo de edad?

### Patrón Split-Apply-Combine
1. **Split:** `df.groupby('col')` divide el DataFrame según los valores únicos de la columna.
2. **Apply:** aplica una función (`mean`, `sum`, `count`…) a cada grupo.
3. **Combine:** junta los resultados en una nueva Serie o DataFrame.

```python
df_titanic.groupby('Pclass')['Age'].mean()                          # media de edad por clase
df_titanic.groupby('Pclass').size()                                 # nº de filas por grupo
df_titanic.groupby('Sex')['Age'].agg(['mean', 'min', 'max'])        # varias estadísticas
df_titanic.groupby(['Pclass', 'Sex'])['Survived'].mean()            # agrupar por 2 columnas
```

**`size()` frente a `count()`:**
- `size()` cuenta **todas** las filas del grupo.
- `count()` cuenta solo los valores **no nulos**.

Agrupar por clase y sexo muestra que las mujeres de 1.ª clase sobrevivieron mucho más que los hombres de 3.ª. Con bucles, eso costaría decenas de líneas.

## 3.8.2 Agregaciones múltiples con `.agg()`

```python
# Una función distinta por columna, con un diccionario
df_titanic.groupby('Pclass').agg({
    'Age':      ['mean', 'std'],
    'Fare':     ['mean', 'max'],
    'Survived': 'mean'
})

# Con una función propia
def range_func(serie):
    return serie.max() - serie.min()

df_titanic.groupby('Pclass')['Age'].agg(range_func)
```

## `.agg()` frente a `.transform()`

`.transform()` devuelve una Serie **del mismo tamaño que el original**: cada fila recibe la estadística de **su** grupo.

```python
class_mean = df_titanic.groupby('Pclass')['Age'].transform('mean')   # 891 filas
df_titanic['Age_relative'] = df_titanic['Age'] - class_mean          # edad respecto a su clase
```

| Método | Qué devuelve | Cuándo usarlo |
|---|---|---|
| `.agg()` | **Un valor por grupo** (tantas filas como grupos) | Resúmenes: "media de edad por clase" → 3 filas |
| `.transform()` | **Un valor por fila** (mismo tamaño que el original) | Añadir una columna: "media de la clase de cada pasajero" → 891 filas |

**Ejemplo de examen:** columna `salario_relativo` (cada empleado frente a la media de su departamento).
Se usa **`transform`**, porque necesitas un valor por empleado:
```python
df['salario_relativo'] = df['salario'] - df.groupby('departamento')['salario'].transform('mean')
```

## Ejercicio clave (Ames): resultados esperados
- Precio medio por `BldgType`:
  - `1Fam` ≈ 185.764 $
  - `TwnhsE` ≈ 181.959 $
  - `Duplex` ≈ 133.541 $
- Barrio con más viviendas: **NAmes (225)**.
- Los 3 barrios más caros:
  - NoRidge ≈ 335.295 $
  - NridgHt ≈ 316.271 $
  - StoneBr ≈ 310.499 $

```python
df_ames.groupby('BldgType')['SalePrice'].mean()
df_ames.groupby('Neighborhood')['SalePrice'].agg(['count', 'mean']).sort_values('mean', ascending=False)
df_ames.groupby('BldgType')['SalePrice'].agg(['count', 'mean', 'min', 'max'])   # todo con un solo método
```

### Trucos útiles
- `serie.idxmax()` / `serie.idxmin()`: la **etiqueta** del valor máximo o mínimo (p. ej., el nombre del barrio).
- `.head(5)` y `.tail(5)` sobre un resultado ordenado dan los top 5 y los bottom 5.
- `.nlargest(5, 'col')` / `.nsmallest(5, 'col')` hacen lo mismo sin ordenar antes.
- `.round(2)` redondea el resultado.
- `.reset_index()` convierte el índice de grupos en una columna normal. Es útil antes de un merge o para exportar.
