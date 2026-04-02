import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def preprocess_data(df):
    df['Car_Age'] = 2024 - df['Year']
    df.drop(['Car_Name', 'Year'], axis=1, inplace=True)
    return df