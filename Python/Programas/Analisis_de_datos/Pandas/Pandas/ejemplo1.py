import pandas as pd

df_customers = pd.DataFrame({
    'CustomerID': [1, 2, 3, 4],
    'Name': ['Alice', 'Bob', 'Carol', 'David']
})
df_orders = pd.DataFrame({
    'OrderID': [101, 102, 103, 104],
    'CustomerID': [1, 1, 2, 5],   # el CustomerID 5 no existe en df_customers
    'Amount': [250, 400, 150, 300]
})

df_inner = pd.merge(df_customers, df_orders, on='CustomerID', how='inner')
df_left  = pd.merge(df_customers, df_orders, on='CustomerID', how='left')
df_outer = pd.merge(df_customers, df_orders, on='CustomerID', how='outer')

print("--- INNER ---")
print(df_inner)
print("\n--- LEFT ---")
print(df_left)
print("\n--- OUTER ---")
print(df_outer)