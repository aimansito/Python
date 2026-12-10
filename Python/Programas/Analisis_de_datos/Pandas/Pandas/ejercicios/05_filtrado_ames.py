# Manos a la Obra (3.6.3): filtrado avanzado del catálogo inmobiliario de Ames
# Criterio: (1) 427 (2) 229 (3) 388 (4) 211 (5) 1334 (6) 1015 filas

# Importamos pandas
import pandas as pd

BASE = 'https://raw.githubusercontent.com/jgarcia314/'
URL = BASE + 'analisis-datos-python-fp/main/data/raw/house_prices.csv'
cols = ['SalePrice', 'OverallQual', 'YearBuilt', 'GrLivArea',
        'Neighborhood', 'BldgType', 'BedroomAbvGr', 'FullBath',
        'LotArea', 'GarageCars']
df_ames = pd.read_csv(URL)[cols]

# 1. Precio de venta superior a 200.000 $
caras = df_ames[df_ames['SalePrice'] > 200000]
print("1. Precio > 200.000 $:", len(caras), "filas")

# 2. Calidad general 8 o superior
alta_calidad = df_ames[df_ames['OverallQual'] >= 8]
print("2. Calidad >= 8:", len(alta_calidad), "filas")

# 3. Construidas a partir del año 2000
modernas = df_ames[df_ames['YearBuilt'] >= 2000]
print("3. Construidas desde 2000:", len(modernas), "filas")

# 4. Alta calidad Y precio > 200.000 $ (cada condición entre paréntesis)
premium = df_ames[(df_ames['OverallQual'] >= 8) & (df_ames['SalePrice'] > 200000)]
print("4. Calidad >= 8 y precio > 200.000 $:", len(premium), "filas")

# 5. Unifamiliar ('1Fam') o adosado en esquina ('TwnhsE') con isin
tipos = df_ames[df_ames['BldgType'].isin(['1Fam', 'TwnhsE'])]
print("5. Tipo 1Fam o TwnhsE:", len(tipos), "filas")

# 6. Superficie habitable entre 1000 y 2000 sq ft con between (ambos incluidos)
medianas = df_ames[df_ames['GrLivArea'].between(1000, 2000)]
print("6. Superficie entre 1000 y 2000:", len(medianas), "filas")

# Extra: la consulta 4 con query (mismo resultado)
premium_q = df_ames.query("OverallQual >= 8 and SalePrice > 200000")
print("\n¿La 4 con query da lo mismo?", premium.equals(premium_q))
