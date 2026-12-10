# Pruebas de práctica: enunciados

Ejercicios **nuevos** (no están en el temario) para practicar antes del examen.
Intenta hacerlos tú primero en un archivo aparte. Las soluciones están en [soluciones.py](soluciones.py).

También tienes [test_conceptos.py](test_conceptos.py): una lista de "¿qué devuelve esto?".
Piensa la respuesta **antes** de ejecutarlo y luego comprueba.

---

## Dataset de partida (cópialo tal cual)

```python
import pandas as pd
import numpy as np

ventas = pd.DataFrame({
    'Fecha':    ['2024-01-05', '2024-01-05', '2024-01-12', '2024-02-02', '2024-02-02',
                 '2024-02-15', '2024-03-01', '2024-03-01', '2024-03-20', '2024-03-20'],
    'Tienda':   ['Madrid', 'Sevilla', 'Madrid', 'Valencia', 'Sevilla',
                 'Madrid', 'Valencia', 'Madrid', 'Sevilla', 'Sevilla'],
    'Producto': ['Café', 'Té', 'Café', 'Zumo', 'Café', 'Té', 'Café', 'Zumo', 'Té', 'Té'],
    'Unidades': [10, 5, 8, None, 12, 7, 9, 4, 6, 6],
    'Precio':   [2.5, 1.8, 2.5, 3.0, 2.5, 1.8, 2.5, 3.0, 1.8, 1.8],
    'Vendedor': [' ana ', 'LUIS', 'Ana', 'marta', 'luis', 'ANA', 'Marta ', 'ana', 'Luis', 'Luis'],
})

tiendas = pd.DataFrame({
    'Tienda':   ['Madrid', 'Sevilla', 'Valencia', 'Bilbao'],
    'Gerente':  ['Pérez', 'Gómez', 'Ruiz', 'Etxeberria'],
    'Metros2':  [120, 80, 95, 110],
})
```

## Bloque A: inspección y selección
1. Aplica el **ritual HID**. ¿Cuántas filas y columnas hay? ¿Qué columna tiene nulos? ¿De qué tipo es `Fecha`?
2. Muestra solo las columnas `Tienda` y `Unidades` de las 3 primeras filas, de **dos formas**: con `.loc` y con `.iloc`.
3. Pon `Fecha` como tipo fecha (`pd.to_datetime`) y comprueba el nuevo `dtype`.

## Bloque B: limpieza
4. Limpia `Vendedor`: quita los espacios y pon la primera letra en mayúscula. Deben quedar exactamente 3 vendedores: Ana, Luis y Marta.
5. Hay una fila **duplicada** completa. Encuéntrala y elimínala.
6. Rellena el nulo de `Unidades` con la **mediana de unidades de ese producto** (pista: `groupby` + `transform`).

## Bloque C: filtrado
7. Ventas de café con más de 8 unidades. Hazlo con sintaxis tradicional y con `.query()`, y comprueba con `.equals()` que dan lo mismo.
8. Ventas de Madrid o Valencia (usa `.isin`) con un precio entre 2 y 3, ambos incluidos.
9. Ventas cuyo vendedor (ya limpio) **no** sea Ana.

## Bloque D: transformación
10. Crea la columna `Importe = Unidades * Precio`.
11. Crea la columna `Mes` con el número de mes (pista: `.dt.month` sobre la fecha).
12. Crea la columna `Tamaño` con `pd.cut` sobre `Importe`: `Pequeña` (≤ 15), `Mediana` (15-25] y `Grande` (> 25).
13. Crea la columna `Oferta` con `np.where`: `'Sí'` si el precio es menor que 2 y `'No'` si no.

## Bloque E: groupby
14. Importe total por tienda, ordenado de mayor a menor.
15. Por producto: nº de ventas, unidades totales e importe medio, con **un solo `.agg()`**.
16. Añade la columna `Pct_Tienda`: el porcentaje que representa cada venta sobre el total de **su** tienda (`transform`).
17. ¿Qué vendedor tiene más importe total? Usa `idxmax`.

## Bloque F: combinación y chaining
18. Haz un `merge` de `ventas` con `tiendas` para añadir el gerente. ¿Qué `how` usarías para que salga **Bilbao**, aunque no tenga ventas? ¿Con qué importe debe aparecer?
19. Calcula las **ventas por m²** de cada tienda (importe total / `Metros2`).
20. **Reto final:** escribe en **una sola cadena** (method chaining) este cálculo: desde `ventas` sin limpiar → quitar duplicados → quitar las filas con `Unidades` nula → crear `Importe` → quedarte con el primer trimestre → importe medio por tienda y producto → redondear a 2 decimales.
