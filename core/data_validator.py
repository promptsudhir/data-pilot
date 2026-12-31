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
        warnings.append("This dataset has few records.")

        recommendations.append("Consider addding more data before Training.")

    return {
        "rows" : rows,
        "columns" : columns,
        "errors" : errors,
        "warnings" : warnings,
        "recommendations" : recommendations

    }    

def duplicate_columns_check(df):
    warnings = []
    recommendations = []
    errors = []
    duplicates = df.columns[df.columns.duplicated()].tolist()
    if len(duplicates)>0:
        warnings.append("Duplicate columns found")
        recommendations.append("Try removing the duplicate columns")
    return {
        "duplicates" : duplicates,
        "has_duplicates" : len(duplicates) > 0,
        "errors": errors,
        "warnings" : warnings,
        "recommendations" : recommendations
    }

def constant_column_check(df):
    constant_columns = []
    errors = []
    warnings = []
    recommendations = []

    for column in df.columns:
        if df[column].nunique() == 1:
            constant_columns.append(column)
            warnings.append(f"{column} has constant values")  
            recommendations.append(f"Try removing {column} before processing")
    return{
        "constant_columns" : constant_columns,
        "has_constant_columns" : len(constant_columns)>0,
        "errors" : errors,
        "warnings" : warnings,
        "recommendations" : recommendations


    }   



def empty_columns_check(df):
    empty_columns = []
    errors = []
    warnings = []
    recommendations = []

    if df.shape[0] > 0:
        for column in df.columns:
            if df[column].isna().all():
                empty_columns.append(column)
                warnings.append(f"{column} has NO values")
                recommendations.append(
                    f"Try adding values or remove the column {column}"
                )

    return {
        "empty_columns": empty_columns,
        "has_empty_columns": len(empty_columns) > 0,
        "errors": errors,
        "warnings": warnings,
        "recommendations": recommendations
    }
      

def missing_values_check(df):
    errors = []
    warnings = []
    recommendations = []
    missing_value_columns = []
    for column in df.columns:
        if df[column].isna().any():
             warnings.append(f"{column} has missing values")
             recommendations.append(f"Try adding values to {column} before processing")
             missing_value_columns.append(column)

    number_of_missing_values = df[missing_value_columns].isna().sum()
    missing_percentage = number_of_missing_values/len(df) * 100
           
    return {
        "missing_value_columns" : missing_value_columns,
        "number_of_missing_values" :number_of_missing_values.to_dict(),
        "missing_percentage" : missing_percentage.to_dict(),
        "errors" : errors,
        "warnings" : warnings,
        "recommendations" : recommendations

    }

def target_column_check(df, target_column):
    errors = []
    warnings = []
    recommendations = []

    if target_column in df.columns:
        missing_values = bool(df[target_column].isna().any())
        all_missing = bool(df[target_column].isna().all())

        if missing_values:
            warnings.append("Target column has missing values")
            recommendations.append(f"Try adding values in {target_column}")

        if all_missing:
            errors.append("Target column has no usable values")

        elif df[target_column].nunique() == 1:
            errors.append("Target column has constant values")

    else:
        missing_values = False
        all_missing = False
        errors.append("Target column does not exist in the dataset")

    return {
        "target_column": target_column,
        "exists": target_column in df.columns,
        "has_missing_values": missing_values,
        "is_constant": (
            bool(df[target_column].nunique() == 1)
            if target_column in df.columns else False
        ),
        "errors": errors,
        "warnings": warnings,
        "recommendations": recommendations
    }



def validate_dataset(df, target_column=None):
    all_errors = []
    all_warnings = []
    all_recommendations = []

    result_1 = None

    if target_column is not None:
        result_1 = target_column_check(df, target_column)
        all_errors.extend(result_1["errors"])
        all_warnings.extend(result_1["warnings"])
        all_recommendations.extend(result_1["recommendations"])

    result_2 = dataset_size_check(df)
    all_errors.extend(result_2["errors"])
    all_warnings.extend(result_2["warnings"])
    all_recommendations.extend(result_2["recommendations"])

    result_3 = duplicate_columns_check(df)
    all_errors.extend(result_3["errors"])
    all_warnings.extend(result_3["warnings"])
    all_recommendations.extend(result_3["recommendations"])

    # Stop column-dependent checks when duplicate names exist
    if result_3["has_duplicates"]:
        return {
            "all_errors": all_errors,
            "all_warnings": all_warnings,
            "all_recommendations": all_recommendations,
            "details": {
                "dataset_size": {
                    "rows": result_2["rows"],
                    "columns": result_2["columns"]
                },
                "duplicate_columns": {
                    "columns": result_3["duplicates"],
                    "has_duplicates": result_3["has_duplicates"]
                },
                "constant_columns": None,
                "empty_columns": None,
                "missing_values": None,
                "target_column": {
                    "name": result_1["target_column"],
                    "exists": result_1["exists"],
                    "has_missing_values": result_1["has_missing_values"],
                    "is_constant": result_1["is_constant"]
                } if result_1 is not None else None
            }
        }

    result_4 = constant_column_check(df)
    all_errors.extend(result_4["errors"])
    all_warnings.extend(result_4["warnings"])
    all_recommendations.extend(result_4["recommendations"])

    result_5 = empty_columns_check(df)
    all_errors.extend(result_5["errors"])
    all_warnings.extend(result_5["warnings"])
    all_recommendations.extend(result_5["recommendations"])

    result_6 = missing_values_check(df)
    all_errors.extend(result_6["errors"])
    all_warnings.extend(result_6["warnings"])
    all_recommendations.extend(result_6["recommendations"])

    return {
        "all_errors": all_errors,
        "all_warnings": all_warnings,
        "all_recommendations": all_recommendations,
        "details": {
            "dataset_size": {
                "rows": result_2["rows"],
                "columns": result_2["columns"]
            },
            "duplicate_columns": {
                "columns": result_3["duplicates"],
                "has_duplicates": result_3["has_duplicates"]
            },
            "constant_columns": {
                "columns": result_4["constant_columns"],
                "has_constant_columns": result_4["has_constant_columns"]
            },
            "empty_columns": {
                "columns": result_5["empty_columns"],
                "has_empty_columns": result_5["has_empty_columns"]
            },
            "missing_values": {
                "columns": result_6["missing_value_columns"],
                "counts": result_6["number_of_missing_values"],
                "percentages": result_6["missing_percentage"]
            },
            "target_column": {
                "name": result_1["target_column"],
                "exists": result_1["exists"],
                "has_missing_values": result_1["has_missing_values"],
                "is_constant": result_1["is_constant"]
            } if result_1 is not None else None
        }
    }
