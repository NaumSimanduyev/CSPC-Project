import pandas as pd

df=pd.read_csv("data/winequality-data.csv")
print("\nDataset (First 5 rows):")
print(df.head())

print("\nShape (Number of observations and columns):")
print(df.shape)

print("\nColumn information:")
df.info()

print("\nDescriptive statistics:")
print(df.describe())

print("\nMissing values in each column:")
print(df.isnull().sum())
print("\nTotal missing values:")
print(df.isnull().sum().sum())

print("\nNumber of dublicate rows:")
print(df.duplicated().sum())

print("\nData types:")
print(df.dtypes)

df=df.dropna()
df=df.drop_duplicates()

print("\nAre all IDs unique?")
print(df["id"].is_unique)

columns_to_check=["fixed.acidity","volatile.acidity","citric.acid","residual.sugar","chlorides","free.sulfur.dioxide","total.sulfur.dioxide","density","pH","sulphates","alcohol"]
print("\nNegative values in each parameter:")
print((df[columns_to_check]<0).sum())

print("\nQuality range:")
print("Minimum:")
print(df["quality"].min())
print("Maximum:")
print(df["quality"].max())