import pandas as pd

def load_data():
    df=pd.read_csv("data/winequality-data.csv")
    print("\nDataset (First 5 rows):")
    print(df.head())

    print("\nShape (Number of observations and columns):")
    print(df.shape)

    print("\nColumn information:")
    df.info() 

    print("\nDescriptive statistics:")
    print(df.describe())

    return df

def clean_duplicateNA(df):
    print("\nMissing values in each column:")
    print(df.isnull().sum())
    print("\nTotal missing values:")
    print(df.isnull().sum().sum())

    print("\nNumber of dublicate rows:")
    print(df.duplicated().sum())

    print("\nData types:")
    print(df.dtypes)

    df=df.dropna()
    df=df.drop_duplicates(subset=[c for c in df.columns if c!="id"]) 

    return df

def check_ids(df):
    print("\nAre all IDs unique?")
    print(df["id"].is_unique)
    return df["id"].is_unique 

def check_negative(df):
    columns_to_check=["fixed.acidity","volatile.acidity","citric.acid","residual.sugar","chlorides","free.sulfur.dioxide","total.sulfur.dioxide","density","pH","sulphates","alcohol"]
    print("\nNegative values in each parameter:")
    print((df[columns_to_check]<0).sum())
    for i in columns_to_check:
        if (df[i]<0).any():
            return 0
    return 1

def check_qualityRange(df):
    print("\nQuality range:")
    print("Minimum:")
    print(df["quality"].min())
    print("Maximum:")
    print(df["quality"].max()) 

    if (df["quality"].min()>=0 and df["quality"].max()<=10):
        return 1
    else:
        return 0

DATA_PATH = "data/winequality-data.csv"

def prepare_data(path=DATA_PATH):
    df = clean_duplicateNA(pd.read_csv(path))
    return df.drop(columns="id").reset_index(drop=True)