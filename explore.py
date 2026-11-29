import pandas as pd

# ex1
df = pd.read_csv('data/retail_sales.csv')

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

#ex2
south = df[df['region'] == 'South']

print(len(south))
print(south.head())

#ex3
top_five = df.sort_values('revenue', ascending=False).head(5)

print(top_five)

#ex4
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print(len(big_south))
print(big_south.head())

#ex5
df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())
print(df['per_unit'].mean())

#ex6
print(df['region'].unique())
print(df['region'].value_counts())

#ex7
selected = df[['region', 'product', 'revenue']]

print(selected.shape)

#ex8
df.to_csv('data/explored.csv', index=False)