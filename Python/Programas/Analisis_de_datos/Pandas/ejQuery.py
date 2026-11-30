import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 200)

BASE = 'https://raw.githubusercontent.com/jgarcia314/'
URL = BASE + 'analisis-datos-python-fp/main/data/raw/house_prices.csv'
df_ames = pd.read_csv(URL)

cols = ['SalePrice', 'OverallQual', 'YearBuilt', 'GrLivArea',
        'Neighborhood', 'BldgType', 'BedroomAbvGr', 'FullBath',
        'LotArea', 'GarageCars']
df_ames = df_ames[cols]

caras = df_ames[df_ames['SalePrice'] > 200000]
print("1. Precio > 200.000 $:", len(caras), "filas") 

alta_calidad = df_ames[df_ames['OverallQual'] >= 8]
print("2. Calidad >= 8:", len(alta_calidad), "filas")

modernas = df_ames[df_ames['YearBuilt'] >= 2000]
print("3. Construidas desde 2000:", len(modernas), "filas") 

premium = df_ames[(df_ames['OverallQual'] >= 8) & (df_ames['SalePrice'] > 200000)]
print("4. Calidad >= 8 Y precio > 200.000 $:", len(premium), "filas")   

tipos = df_ames[df_ames['BldgType'].isin(['1Fam', 'TwnhsE'])]
print("5. Tipo 1Fam o TwnhsE:", len(tipos), "filas")   

medianas = df_ames[df_ames['GrLivArea'].between(1000,2000)]
print("6. Superficie entre 1000 y 2000:",len(medianas),"filas")

print("\nPrimeras viviendas premium (calidad >= 8 y precio > 200.000 $):")
print(premium.head())

print("\nPrimeras viviendas premium(calidad>=8 y precio > 200.000$):")
print(premium.head())