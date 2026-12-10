# Pandas — Apuntes de estudio (Tema 3: "Pandas: el dialecto de los datos")

Apuntes extraídos del temario (`../temario.pdf`, págs. 69-118).

## Orden de estudio

| Nº | Archivo | Apartados del temario |
|----|---------|------------------------|
| 1 | [01_series_y_dataframes.md](01_series_y_dataframes.md) | 3.1-3.3 Instalación, Pandas vs Excel, Series, DataFrame, ritual HID |
| 2 | [02_carga_de_datos.md](02_carga_de_datos.md) | 3.4 CSV, URL, Excel, JSON, SQL, Parquet, HTML |
| 3 | [03_seleccion.md](03_seleccion.md) | 3.5 Columnas, `.loc`, `.iloc` |
| 4 | [04_filtrado.md](04_filtrado.md) | 3.6 Filtrado booleano, `& \| ~`, `isin`, `between`, `.str`, `.query()` |
| 5 | [05_ordenacion_y_groupby.md](05_ordenacion_y_groupby.md) | 3.7-3.8 `sort_values`, `groupby`, `agg`, `transform` |
| 6 | [06_nulos_y_duplicados.md](06_nulos_y_duplicados.md) | 3.9 `isnull`, `dropna`, `fillna`, duplicados |
| 7 | [07_transformacion.md](07_transformacion.md) | 3.10 Nuevas columnas, `assign`, `.loc` condicional, `apply`, `.str`, regex |
| 8 | [08_combinacion.md](08_combinacion.md) | 3.11 `concat`, `merge` (inner/left/right/outer) |
| 9 | [09_method_chaining_y_exportar.md](09_method_chaining_y_exportar.md) | 3.12-3.13 Method chaining, `pipe`, exportar |
| 10 | [10_preguntas_reflexion.md](10_preguntas_reflexion.md) | Todas las "Preguntas de Reflexión" respondidas |
| ★ | [chuleta.md](chuleta.md) | Resumen de 1 página para repasar antes del examen |

## Resto de carpetas

- `../ejemplos/`: un script por apartado con el código del temario, comentado y ejecutable.
- `../ejercicios/`: los "Manos a la Obra" del temario resueltos, cada uno con su criterio de éxito comprobado.
- `../pruebas/`: ejercicios extra para practicar (enunciados y soluciones aparte) y un test de autoevaluación.

## Datasets que usa el temario

```python
BASE = 'https://raw.githubusercontent.com/jgarcia314/'
URL_AMES    = BASE + 'analisis-datos-python-fp/main/data/raw/house_prices.csv'  # 1460 x 81
URL_TITANIC = BASE + 'analisis-datos-python-fp/main/data/raw/titanic.csv'       # 891 x 12
```

## Checklist final del tema (3.14)

- [ ] Cargar un dataset desde CSV o URL y diagnosticar tipos y nulos con `.info()` y `.describe()`.
- [ ] Seleccionar filas y columnas con `.loc[]` (etiquetas) e `.iloc[]` (posiciones) sin confundirlos.
- [ ] Filtrar con `&`, `|`, `~` y reescribir los filtros con `.query()`.
- [ ] Usar `.isin()`, `.between()` y el accesor `.str` como filtros de conveniencia.
- [ ] Agrupar con `groupby` y elegir entre `.agg()` y `.transform()`.
- [ ] Manejar nulos: detectar, eliminar filas o columnas, imputar con mediana, moda o constante.
- [ ] Crear columnas con asignación directa, `.assign()` o `.loc[]` según el contexto.
- [ ] Combinar DataFrames con `pd.concat()` y `pd.merge()` eligiendo el JOIN correcto.
- [ ] Encadenar operaciones con method chaining y extraer lógica a funciones con `.pipe()`.
