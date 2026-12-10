# Test de conceptos: "¿qué devuelve esto?"
# Cómo usarlo: lee cada PREGUNTA, piensa la respuesta y ejecuta para comprobar.
# Cada comprobación con assert falla (AssertionError) si la afirmación no es cierta.

# Importamos pandas y numpy
import pandas as pd
import numpy as np

# Contador de preguntas superadas
correctas = 0


def comprobar(numero, pregunta, condicion, explicacion):
    # Muestra la pregunta y la explicación, y verifica la afirmación
    global correctas
    assert condicion, f"Falla la pregunta {numero}"
    correctas += 1
    print(f"{numero:2d}. {pregunta}\n    -> {explicacion}\n")


df = pd.DataFrame({'Name': ['Ana', 'Bob', 'Carl', 'Dani'],
                   'Age': [28, 34, None, 45],
                   'City': ['Madrid', 'Sevilla', 'Madrid', 'Bilbao']},
                  index=['a', 'b', 'c', 'd'])

comprobar(1, "¿Qué tipo devuelve df['Age']? ¿Y df[['Age']]?",
          isinstance(df['Age'], pd.Series) and isinstance(df[['Age']], pd.DataFrame),
          "Corchetes simples -> Serie; corchetes dobles -> DataFrame")

comprobar(2, "¿Cuántas filas da df.loc['a':'c']? ¿Y df.iloc[0:2]?",
          len(df.loc['a':'c']) == 3 and len(df.iloc[0:2]) == 2,
          ".loc incluye el final (3 filas); .iloc lo excluye (2 filas)")

comprobar(3, "df.shape ¿es un método o un atributo?",
          df.shape == (4, 3),
          "Atributo: df.shape (sin paréntesis) -> (4, 3). df.shape() da TypeError")

comprobar(4, "¿Qué da df['Age'].count() frente a len(df)?",
          df['Age'].count() == 3 and len(df) == 4,
          "count() ignora los NaN (3); len cuenta todas las filas (4)")

comprobar(5, "groupby('City').size() frente a groupby('City')['Age'].count() para Madrid",
          df.groupby('City').size()['Madrid'] == 2 and df.groupby('City')['Age'].count()['Madrid'] == 1,
          "size cuenta filas (2); count cuenta no nulos (1, Carl no tiene edad)")

comprobar(6, "¿between(28, 34) incluye a Ana (28) y a Bob (34)?",
          df['Age'].between(28, 34).sum() == 2,
          "Sí: between incluye los dos extremos")

comprobar(7, "¿Cuántas filas tiene groupby('City')['Age'].agg('mean')? ¿Y con transform?",
          len(df.groupby('City')['Age'].agg('mean')) == 3 and len(df.groupby('City')['Age'].transform('mean')) == 4,
          "agg -> una fila por grupo (3 ciudades); transform -> una por fila (4)")

copia = df.assign(Edad2=lambda x: x['Age'] * 2)
comprobar(8, "Tras df.assign(Edad2=...), ¿tiene df la columna Edad2?",
          'Edad2' not in df.columns and 'Edad2' in copia.columns,
          "No: assign devuelve una COPIA; el original no cambia")

df.sort_values('Age', ascending=False)
comprobar(9, "Si haces df.sort_values('Age') sin reasignar, ¿cambia df?",
          list(df.index) == ['a', 'b', 'c', 'd'],
          "No: hay que reasignar -> df = df.sort_values('Age')")

comprobar(10, "¿Dónde coloca sort_values los NaN?",
          df.sort_values('Age').index[-1] == 'c',
          "Al final (por defecto na_position='last')")

comprobar(11, "¿Qué devuelve df['Age'].mean() si hay un NaN?",
          df['Age'].mean() == (28 + 34 + 45) / 3,
          "Ignora el NaN: (28+34+45)/3 = 35.67")

a = pd.DataFrame({'id': [1, 2, 3], 'x': [10, 20, 30]})
b = pd.DataFrame({'id': [2, 3, 4], 'y': [5, 6, 7]})
comprobar(12, "merge inner / left / outer entre ids [1,2,3] y [2,3,4]: ¿cuántas filas?",
          (len(pd.merge(a, b, on='id')), len(pd.merge(a, b, on='id', how='left')),
           len(pd.merge(a, b, on='id', how='outer'))) == (2, 3, 4),
          "inner 2 (ids 2,3); left 3 (todos los de a); outer 4 (ids 1,2,3,4)")

comprobar(13, "En el left join, ¿de qué tipo pasa a ser la columna y?",
          pd.merge(a, b, on='id', how='left')['y'].dtype == 'float64',
          "float64: el NaN del id 1 obliga a pasar de int a float")

comprobar(14, "pd.concat([a, a]) sin ignore_index: ¿cómo queda el índice?",
          list(pd.concat([a, a]).index) == [0, 1, 2, 0, 1, 2],
          "Se repite (0,1,2,0,1,2). Con ignore_index=True -> 0..5")

comprobar(15, "pd.cut(28, bins=[0, 28, 60]): ¿a qué intervalo va el 28?",
          str(pd.cut(pd.Series([28]), bins=[0, 28, 60])[0]) == '(0, 28]',
          "A (0, 28]: los intervalos están cerrados por la derecha")

comprobar(16, "s.map({'male': 'H'}) con un valor 'female': ¿qué sale?",
          pd.isna(pd.Series(['female']).map({'male': 'H'})[0]),
          "NaN: map deja en NaN lo que no está en el diccionario")

comprobar(17, "df.dropna() ¿cuántas filas deja? ¿Y dropna(subset=['City'])?",
          len(df.dropna()) == 3 and len(df.dropna(subset=['City'])) == 4,
          "dropna() quita a Carl (3 filas); City no tiene nulos (4 filas)")

comprobar(18, "¿Qué devuelve df['City'].mode()?",
          isinstance(df['City'].mode(), pd.Series) and df['City'].mode()[0] == 'Madrid',
          "Una SERIE (puede haber empates); por eso se usa .mode()[0]")

try:
    df[(df['Age'] > 30) and (df['City'] == 'Madrid')]
    error_and = False
except ValueError:
    error_and = True
comprobar(19, "¿Qué pasa si usas 'and' en vez de '&' con Series?",
          error_and,
          "ValueError: The truth value of a Series is ambiguous")

limite = 30
comprobar(20, "¿Cómo se usa una variable externa en query?",
          len(df.query("Age > @limite")) == 2,
          "Con @: df.query('Age > @limite') -> Bob y Dani")

comprobar(21, "¿np.where(cond, 'A', 'B') devuelve una Serie?",
          isinstance(np.where(df['Age'] > 30, 'A', 'B'), np.ndarray),
          "No: devuelve un array de NumPy (al asignarlo a una columna se convierte)")

try:
    df.loc[0]
    error_loc = False
except KeyError:
    error_loc = True
comprobar(22, "Con índice ['a','b','c','d'], ¿qué hace df.loc[0]?",
          error_loc,
          "KeyError: .loc busca la ETIQUETA 0. Para la primera fila usa df.iloc[0]")

print(f"✔ {correctas}/22 conceptos comprobados")
