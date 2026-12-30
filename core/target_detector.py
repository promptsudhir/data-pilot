

def target_detector(df, target_column):
    errors = []
    warnings = []
    missing_count = 0
    X = None
    y = None
    columns = df.columns
    if target_column in columns:
        X = df.drop(columns = [target_column])
        y = df[target_column]
        if df[target_column].isna().any():
            warnings.append(f"{target_column} column has missing values")
            missing_count = df[target_column].isna().sum()
        if X.shape[1] == 0:
             errors.append(f"Dataset has no other columns except {target_column}")
    else :
        errors.append("Target column does not exist in the dataset")
   

    return {
        "warnings" : warnings,
        "missing_count" : missing_count,
        "has_missing_values" : bool(missing_count > 0),
        "target_column" : target_column,
        "errors" : errors,
        "X" : X,
        "y" : y,
        

    }    
