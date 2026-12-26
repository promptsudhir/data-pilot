
import pandas as pd
def dataset_overview(df):
    return{
        "rows" : df.shape[0],
        "columns" : df.shape[1],
        "null_values " :int( df.isnull().sum().sum())
    }
    
def column_information(df):
    return {
        "column_names" : df.columns.tolist(),
        "data_types" : df.dtypes.astype(str).to_dict()
    }

def duplicate_summary(df):
    return{
        "duplicate_rows" : int(df.duplicated().sum()),
        "duplicate_percentage" :int (df.duplicated().mean()*100)
    }

def numerical_statistics(df):
    return {
        "description" : df.describe()
    }

def categorical_statistics(df):
    categorial_columns = df.select_dtypes(include = ["object","bool", "category"])
    statistics = {}

    for column in categorial_columns.columns:
        frequency = categorial_columns[column].value_counts()

        statistics[column] = {
            "unique_values" :int(categorial_columns[column].nunique()),
            "most_frequent" : frequency.index[0] if not frequency.empty else None,
            "frequency" : frequency.to_dict()

        }
    return statistics


def profile_dataset(df):
    profile = {
        "overview": dataset_overview(df),
        "columns" : column_information(df),
        "duplicates" : duplicate_summary(df),
        "statistics" : numerical_statistics(df),
        "categorical" : categorical_statistics(df)


    }


    return profile