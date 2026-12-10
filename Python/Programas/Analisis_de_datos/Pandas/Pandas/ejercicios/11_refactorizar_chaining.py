# Manos a la Obra (3.12): refactorizar a method chaining
# Criterio: una sola expresión entre paréntesis, sin variables intermedias,
#           con el mismo resultado que la versión paso a paso

# Importamos pandas
import pandas as pd

BASE = 'https://raw.githubusercontent.com/jgarcia314/'
df_titanic = pd.read_csv(BASE + 'analisis-datos-python-fp/main/data/raw/titanic.csv')

# --- 1. Código base "paso a paso" (con variables temporales) ---
df_temp1 = df_titanic[df_titanic['Age'].notna()]
df_temp2 = df_temp1[df_temp1['Age'] >= 18]
df_temp3 = df_temp2.groupby('Pclass')['Fare'].mean()
df_temp4 = df_temp3.sort_values(ascending=False)
resultado_paso_a_paso = df_temp4.round(2)

# --- 2 y 3. Una sola expresión con filtrado, agrupación, agregación y redondeo ---
resultado_chaining = (df_titanic
    .dropna(subset=['Age'])
    .loc[lambda x: x['Age'] >= 18]
    .groupby('Pclass')['Fare']
    .mean()
    .sort_values(ascending=False)
    .round(2)
)

# --- 4. Bonus: los filtros con query dentro de la cadena ---
resultado_query = (df_titanic
    .query("Age.notna() and Age >= 18")
    .groupby('Pclass')['Fare']
    .mean()
    .sort_values(ascending=False)
    .round(2)
)

print("Tarifa media de adultos por clase:")
print(resultado_chaining)
print("\n¿chaining == paso a paso?", resultado_chaining.equals(resultado_paso_a_paso))
print("¿query == paso a paso?", resultado_query.equals(resultado_paso_a_paso))
