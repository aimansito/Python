# Manos a la Obra (3.3.1): Series vs. listas — temperaturas de la semana
# Criterio de éxito: máximo ≈ 81.0 °F y media ≈ 73.94 °F

# Importamos pandas
import pandas as pd

# 1. Serie con las temperaturas máximas en Celsius
# 2. Índice con los días de la semana
dias = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']
temperaturas = pd.Series([22.5, 25.0, 19.8, 27.3, 21.0, 24.5, 23.0],
                         index=dias, name='Temperatura_C')
print("Temperaturas en Celsius:")
print(temperaturas)

# 3. Convertir TODA la Serie a Fahrenheit sin bucles: F = C * 9/5 + 32
fahrenheit = temperaturas * 9 / 5 + 32
fahrenheit.name = 'Temperatura_F'
print("\nTemperaturas en Fahrenheit:")
print(fahrenheit.round(2))

# 4. Solo el fin de semana (acceso por etiquetas)
print("\nFin de semana:")
print(fahrenheit[['Sábado', 'Domingo']])

# 5. Temperatura media de la semana en Fahrenheit
media = fahrenheit.mean()
print(f"\nMáximo: {fahrenheit.max():.1f} °F")
print(f"Media semanal: {media:.2f} °F")
