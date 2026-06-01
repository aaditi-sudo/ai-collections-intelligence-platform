import pandas as pd
def load_data(path):
    df = pd.read_csv(path)
    return df
def handle_missing_values(df):
    df['MonthlyIncome'] = df['MonthlyIncome'].fillna(df['MonthlyIncome'].median())
    df['NumberOfDependents'] = df['NumberOfDependents'].fillna(df['NumberOfDependents'].median())
    return df
def remove_unnecessary_columns(df):
    if 'Unnamed: 0' in df.columns:
        df = df.drop('Unnamed: 0', axis=1)
    return df