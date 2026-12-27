import pandas as pd

def dataset_size_check(df):
    errors = []
    warnings = []
    recommendations = []

    rows, columns = df.shape

    if rows == 0:
        errors.append("This dataset has no records.")

    if columns < 2:
        errors.append("Dataset must contain atleast 2 columns.")                 

    if 0 < rows < 100:
        warnings.append("This dataset has ver few records.")

        recommendations.append("Consider addding more data before Training.")

    return {
        "errors" : errors,
        "warnings" : warnings,
        "recommendations" : recommendations

    }    

def duplicate_columns_check(df):
    duplicates = df.columns[df.columns.duplicated()].tolist()
    return {
        "duplicates" : duplicates,
        "has_duplicates" : len(duplicates) > 0
    }

def constant_column_check(df):
    constant_columns = []
    for column in df.columns:
        if df[column].nunique() == 1:
            constant_columns.append(column)

    return{
        "constant_colummns" : constant_columns,
        "has_constant_columns" : len(constant_columns)>0
    }   


def empty_columns_check(df):
    empty_columns = []

    for column in df.columns:
        if df[column].isna().all():
            empty_columns.append(column)
    return {
        "empty_columns" : empty_columns,
        "has_empty_columns": len(empty_columns)>0
    }        

def missing_values_check(df):
    missing_value_columns = []
    for column in df.columns:
        if df[column].isna().any():
            missing_value_columns.append(column)

    number_of_missing_values = df[missing_value_columns].isna().sum()
    missing_percentage = number_of_missing_values/len(df) * 100
           
    return {
        "missing_value-columns" : missing_value_columns,
        "number_of_missing_values" :number_of_missing_values.to_dict(),
        "missing_percentage" : missing_percentage.to_dict()
    }

def target_column_check(df, target_column):
    errors = []
    warnings = []

    if target_column in df.columns:
        if df[target_column].isna().any():
            warnings.append("Target column has missing values")
        if df[target_column].nunique()==1:
            errors.append("Target column has constant values")
    else:
        errors.append("Target column does not exist in the dataset")       


    return {
        "target_column" : target_column,
        "exists" : target_column in df.columns,
        "has_missing_values" : df[target_column].isna().any() if target_column in df.columns else False,
        "is_constant" : df[target_column].nunique() == 1 if target_column in df.columns else False,
        'errors' : errors,
        "warnings" : warnings

    }

def validate_dataset(df , target_column = None):
    error_1 = dataset_size_check(df)["errors"]
    error_2 = duplicate_columns_check(df)["errors"]
    error_3 = constant_column_check(df)["errors"]
    error_4 = empty_columns_check(df)["errors"]
    error_5 = target_column_check(df)["errors"]
    all_errors = all_errors.extend(error_1,error_2,error_3,error_4,error_5)

    return {
        "all_errors" : all_errors
    }

    




    