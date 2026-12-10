# 2. Carga de datos (3.4)

Casi nunca crearás DataFrames a mano: lo normal es **cargarlos de archivos**.

## 3.4.1 CSV

CSV = *Comma-Separated Values*.
- Es texto plano: una fila por línea y los valores separados por un delimitador.
- La primera línea es la **cabecera**.
- En Europa se usa mucho el `;` porque la coma es el separador decimal.

```
name,age,city
Alice,28,New York
Bob,35,Los Angeles
```

```python
# Parámetros habituales de pd.read_csv()
df = pd.read_csv(
    'data.csv',
    sep=',',                     # separador (coma por defecto)
    encoding='utf-8',            # codificación
    na_values=['NA', 'N/A', ''], # valores que se tratan como nulos
    parse_dates=['Date'],        # convertir la columna a datetime
    index_col='ID'               # usar esa columna como índice
)
```

### Desde una URL (lo más habitual)

```python
BASE = 'https://raw.githubusercontent.com/jgarcia314/'
url  = BASE + 'analisis-datos-python-fp/main/data/raw/house_prices.csv'
df_ames = pd.read_csv(url)
print(f"Dataset cargado: {df_ames.shape[0]} filas x {df_ames.shape[1]} columnas")
# Dataset cargado: 1460 filas x 81 columnas
df_ames[['SalePrice', 'OverallQual', 'GrLivArea', 'Neighborhood']].head(3)
```

**Error común (codificación):** si ves caracteres raros en lugar de tildes o ñ, el archivo no está en UTF-8.
→ Prueba `encoding='latin-1'` o `encoding='iso-8859-1'`.

## 3.4.2 Otros formatos

| Formato | Descripción | Función |
|---|---|---|
| **Excel (.xlsx)** | Varias hojas y formato de celda. Necesita `openpyxl` | `pd.read_excel()` |
| **JSON** | Texto clave-valor anidado, el formato típico de las APIs | `pd.read_json()` |
| **SQL** | Consulta SELECT a una base de datos. Necesita `SQLAlchemy` | `pd.read_sql()` |
| **Parquet** | Binario columnar, muy eficiente. Estándar en Big Data y la nube | `pd.read_parquet()` |
| **HTML** | Saca las tablas `<table>` de una web | `pd.read_html()` |

La sintaxis es igual que `read_csv`: **cambia la función, no el patrón**.

```python
df = pd.read_excel('archivo.xlsx', sheet_name='Sheet1')
df = pd.read_json('archivo.json')

from sqlalchemy import create_engine
engine = create_engine('postgresql://usuario:password@host:puerto/database')
df = pd.read_sql('SELECT * FROM table', con=engine)

df = pd.read_parquet('archivo.parquet')
df = pd.read_html('https://es.wikipedia.org/wiki/Anexo:Paises')[0]  # devuelve una LISTA de tablas
```

## Ejercicio clave del tema: dataset de Ames (casas de Iowa)

```python
cols = ['SalePrice', 'OverallQual', 'YearBuilt', 'GrLivArea',
        'Neighborhood', 'BldgType', 'BedroomAbvGr', 'FullBath',
        'LotArea', 'GarageCars']
df_ames = df_ames[cols]
```

Resultado esperado:
- **1460 filas × 10 columnas**, sin nulos.
- Las columnas numéricas son `int64` y `Neighborhood` y `BldgType` son texto.
- `SalePrice.mean()` ≈ **180.921 $**.

### Qué significa cada columna

| Columna | Significado |
|---|---|
| `SalePrice` | Precio de venta ($) |
| `OverallQual` | Calidad general (1-10) |
| `YearBuilt` | Año de construcción |
| `GrLivArea` | Superficie habitable (pies²) |
| `Neighborhood` | Barrio |
| `BldgType` | Tipo de edificio: `1Fam` unifamiliar, `TwnhsE` adosado de esquina, `Twnhs` adosado, `Duplex`, `2fmCon` |
| `BedroomAbvGr` | Dormitorios |
| `FullBath` | Baños completos |
| `LotArea` | Superficie de la parcela |
| `GarageCars` | Plazas de garaje |
