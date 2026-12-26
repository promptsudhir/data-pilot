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