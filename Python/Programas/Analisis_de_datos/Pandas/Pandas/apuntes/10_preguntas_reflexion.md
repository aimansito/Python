# 10. Preguntas de reflexión del temario (respondidas)

Respuestas cortas, para repasar. Las preguntas son del temario y las respuestas son una propuesta.

---

**3.2 · ¿Cuándo es mejor Excel que Pandas? ¿Y cuándo usar los dos?**
- **Excel es mejor:** para un informe puntual y pequeño que va a editar a mano alguien que no programa, por ejemplo un presupuesto o una lista de 200 clientes.
- **Los dos juntos:** Pandas limpia y procesa millones de filas automáticamente y exporta el resultado con `to_excel()`. El equipo de negocio lo revisa en Excel con tablas dinámicas.

**3.3.1 · Si una Serie es un array de NumPy con etiquetas, ¿por qué no usar solo NumPy?**
Las Series aportan tres cosas:
- **Acceso por nombre:** `notas['Physics']` es más claro que `notas[2]`.
- **Alineación automática por índice** al operar entre Series.
- **Gestión de `NaN`** y métodos estadísticos ya hechos.

El código es más legible y más robusto: si se reordenan los datos, la etiqueta sigue apuntando al valor correcto.

**3.3.1 · ¿Qué aporta un índice con etiquetas (días, códigos) frente a uno numérico?**
Identifica cada fila por su significado (`'P003'`, `'Sábado'`) y no por la posición, que cambia al filtrar u ordenar.
El índice numérico es preferible cuando las filas no tienen un identificador natural, como registros de log o filas anónimas, o cuando solo importa el orden.

**3.3.2 · Dataset de 500.000 filas: ¿qué buscas en cada paso de HID? ¿Qué detecta `info()` que no detecta `describe()`?**
- **head:** si se cargó bien (separador, cabecera, columnas con sentido).
- **info:** tipos y nulos por columna.
- **describe:** rangos, medias y valores raros (outliers, mínimos negativos imposibles).

`info()` detecta **columnas numéricas leídas como texto (`object`)** y los **nulos**. `describe()` simplemente no muestra esas columnas, así que el problema pasa desapercibido.

**3.4 · Excel de 15 hojas × 200.000 filas: ¿en qué formato lo guardas tras procesarlo?**
- **Parquet:** binario, comprimido, rápido y conserva los tipos. Ideal para un **pipeline de ML**.
- **Excel o CSV:** si el destinatario es el **equipo de negocio**. Excel es lo que saben abrir, aunque tiene un límite de unas 1.048.576 filas por hoja.

**3.5.2 · Índice de fechas: ¿qué da `df.iloc[0]`? ¿Y `df.loc[0]`?**
- `iloc[0]` → la **primera fila**, por posición.
- `loc[0]` → **`KeyError`**: busca la etiqueta 0, y en un índice de fechas no existe.

**3.6.2 · ¿Por qué Pandas usa `&`, `|`, `~` y no `and`, `or`, `not`?**
- `and`, `or` y `not` necesitan convertir cada lado en **un único booleano**. Una Serie tiene muchos valores, así que Python lanza `ValueError: truth value of a Series is ambiguous`.
- `&`, `|` y `~` son operadores *bitwise* que Pandas redefine para trabajar **elemento a elemento**.

**3.6.4 · `.query()` recibe texto: ¿qué riesgo hay si viene de un input de usuario en una web?**
**Inyección de código**, como la inyección SQL: el usuario podría meter expresiones que no esperas.
Cómo evitarlo:
- No construyas la cadena con lo que escribe el usuario.
- Valida la entrada (lista blanca de columnas y valores).
- Pasa los valores con `@variable` o usa el filtrado tradicional con máscaras.

**3.7 · Ranking de vendedores: ¿cuándo te interesa `reset_index(drop=False)`?**
Cuando el índice original **tiene información**, como el ID del vendedor o su posición anterior. Al pasarlo a columna se conserva, por ejemplo para cruzarlo después con otra tabla con merge.

**3.8 · `salario_relativo` respecto a la media del departamento: ¿`.agg()` o `.transform()`?**
`.transform()`, porque necesitas **un valor por empleado** (el mismo número de filas que el original):
```python
df['salario_relativo'] = df['salario'] - df.groupby('departamento')['salario'].transform('mean')
```

**3.8 · ¿La categoría con mayor beneficio medio es la de mayor volumen de ventas?**
En Ames, no:
- El barrio con más ventas es NAmes (225), con un precio medio de solo unos 145.847 $.
- El más caro es NoRidge (unos 335.295 $), con solo 41 ventas.

Hacen falta **las dos métricas**: la media sola esconde que hay pocas ventas, y el volumen solo esconde que el margen es bajo. **Ingreso total = media × volumen.**

**3.9 · Columna `Ingresos` con un 40 % de nulos: ¿qué preguntas haces antes de imputar?**
- ¿Por qué faltan?
- ¿Son **aleatorios** o **sistemáticos**? Por ejemplo, que solo los clientes con poca renta no declaren ingresos.
- Si son sistemáticos, imputar la media **sesga** los datos hacia arriba.

Opciones:
- Una columna indicadora `ingresos_faltan`.
- Imputar por grupo.
- Avisar a negocio.

**3.9.2 · Titanic: ¿por qué imputar la edad por clase y no con la mediana global?**
La edad depende de la clase: la mediana es 37 en 1.ª y 24 en 3.ª. Imputar por grupo da valores más realistas.

**¿Qué se pierde al eliminar `Cabin`?**
La cubierta (la letra) y si el pasajero **tenía camarote registrado**, que está relacionado con la clase y con la supervivencia. Por eso se guarda antes en `Has_Cabin`.

**¿Cuándo NUNCA imputar?**
- Cuando el nulo **es la variable objetivo** (`Survived`).
- Cuando los nulos son casi toda la columna.
- Cuando el dato es crítico y no se puede inventar (diagnósticos médicos, identificadores).
- Cuando son muy pocas filas (< 5 %): es mejor eliminarlas.

**3.9.3 · Pipeline con 3 fuentes: ¿cuándo aplicas `drop_duplicates`?**
**Después de combinar y antes de imputar.** Los duplicados aparecen al juntar fuentes, y si imputas antes, cuentan doble en las medias y modas que usas para rellenar.

**3.10.3 · Reescribir `calculate_score` sin `.apply()`. ¿Cuándo es imposible evitarlo?**
```python
score = (np.where(df['Pclass'] == 1, 3, 0)
       + np.where(df['Sex'] == 'female', 2, 0)
       + np.where(df['Age'] < 18, 1, 0))
```
Es imposible evitar `.apply()` cuando la lógica no se puede expresar con operaciones de columna. Por ejemplo:
- Llamar a una API o una función externa por cada fila.
- Parsear texto muy irregular.
- Usar bucles con estado.

**3.10.4 · Normalizar `"REF-001-ES"`, `"ref-002-fr"`, `"Ref-003-de"` a `"REF-001-ES"`.**
```python
s.str.strip().str.upper()
```
Si hay separadores distintos, añade antes `.str.replace('_', '-')`.

**3.10.4 · Feature engineering: ¿qué columna es más predictiva de la supervivencia?**
**`Title_Simple`**:
- Combina sexo y edad: "Master" = niño, "Mrs" y "Miss" = mujeres.
- Recoge la regla histórica de "mujeres y niños primero". Los Mr sobrevivieron un 16 %, frente a un 70-80 % de Mrs y Miss.

**3.11.2 · Inner entre clientes (100) y pedidos (500) da 320 filas: ¿qué significa? ¿Cómo encuentras los clientes sin pedidos?**
- 180 pedidos tienen un `CustomerID` que no existe en clientes: son **huérfanos**, un problema de calidad de datos.
- Los clientes sin pedidos se encuentran con un **left join** desde clientes y filtrando `OrderID` nulo (o con `indicator=True` y `_merge == 'left_only'`).

**3.11.2 · ¿Qué podrías sacar con una tabla de clientes en la librería?**
- Ventas por ciudad, edad o segmento.
- Clientes más fieles y ticket medio por cliente.
- Recomendaciones del tipo "quien compró X también compró Y".
- Detectar clientes que han dejado de comprar.

**3.12 · Nivel 1 (paso a paso) frente a Nivel 3 (`.pipe(filtrar_adultos_activos)`).**
- El nombre de la función explica **la intención** de negocio y no solo el cómo.
- Se puede **reutilizar y testear** por separado.

El Nivel 1 se justifica al **depurar**, al aprender o cuando necesitas ver cada resultado intermedio.

**3.13 · DataFrame de 2 millones de filas que se reutiliza en el mismo proyecto Python: ¿CSV, Parquet o Pickle?**
- **Parquet:** rápido, comprimido, conserva los tipos y es compatible con otras herramientas (Spark, R, la nube).
- **Pickle:** también rápido y fiel, pero **solo sirve en Python** y no es seguro abrir pickles de origen desconocido.
- **CSV:** el más lento y pesado, y pierde los tipos.
