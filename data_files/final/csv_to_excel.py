import pandas as pd

df_D1 = pd.read_csv('/Users/lustrousparadox/Programming files/projects/MDSA-DataDash/final/CSVs/Only Disney Data - Disney Movies Cleaned.csv')
df_D1_G = pd.read_csv('/Users/lustrousparadox/Programming files/projects/MDSA-DataDash/final/CSVs/Only Disney Data - Genre Expanded.csv')

df_D2 = pd.read_csv('/Users/lustrousparadox/Programming files/projects/MDSA-DataDash/final/CSVs/Non Disney Movies Data - Non Disney Dataset.csv')
df_D2_G = pd.read_csv('/Users/lustrousparadox/Programming files/projects/MDSA-DataDash/final/CSVs/Non Disney Movies Data - Genre Expanded.csv')

df_D2.to_excel("/Users/lustrousparadox/Programming files/projects/MDSA-DataDash/final/XLSX/Non Disney Movies Data - Non Disney Dataset.xlsx", index=False)
df_D2_G.to_excel("/Users/lustrousparadox/Programming files/projects/MDSA-DataDash/final/XLSX/Non Disney Movies Data - Genre Expanded.xlsx", index=False)

df_D1.to_excel("/Users/lustrousparadox/Programming files/projects/MDSA-DataDash/final/XLSX/Only Disney Data - Disney Movies Cleaned.xlsx", index=False)
df_D1_G.to_excel("/Users/lustrousparadox/Programming files/projects/MDSA-DataDash/final/XLSX/Only Disney Data - Genre Expanded.xlsx", index=False)