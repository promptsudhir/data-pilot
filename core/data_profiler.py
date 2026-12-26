
import pandas as pd
def dataset_overview(df):
    return{
        "rows" : df.shape[0],
        "columns" : df.shape[1],
        "null_values " : df.isnull().sum().sum()
    }
    
def column_information(df):
    return {
        "column_names" : df.columns.tolist(),
        "data_types" : df.dtypes.astype(str).to_dict()
    }

def duplicate_summary(df):
    return{
        "duplicate_rows" : int(df.duplicated().sum()),
        "duplicate_percentage" : df.duplicated().mean()*100
    }

def numerical_statistics(df):
    return {
        "description" : df.describe()
    }

def categorial_statistics(df):
    categorial_columns = df.select_dtypes(include = ["object","bool", "category"])
    statistics = {}

    for column in categorial_columns.columns:
        frequency = categorial_columns[column].value_counts()

        statistics[column] = {

        }
        