

def target_detector(df, target_column):
    errors = []
    X = None
    y = None
    columns = df.columns
    if target_column in columns:
        X = df.drop(columns = [target_column])
        y = df[target_column]
    else :
        errors.append("Target column does not exist in the dataset")

    return {
        "target_column" : target_column,
        "errors" : errors,
        "X" : X,
        "y" : y,

    }    
