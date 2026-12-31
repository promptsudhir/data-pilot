import pandas as pd

def problem_detector( y , target_column):
    warnings = []
    errors = []
    recommendations =[]
    missing_count  = y.isna().sum()

    if missing_count > 0:
        warnings.append(f"Target column has {missing_count} missing values")

   
    y_clean = y.dropna()
    problem_type = "uncertain"
    classification_type = None
    confidence = None
    unique_values = y_clean.unique()
    classes = unique_values
    number_of_classes = None



    if len(unique_values) == 0:
        problem_type = "uncertain"
        classification_type = None
        number_of_classes = None
        confidence = "low"
        classes = None        
        errors.append("Target column has no values")
        recommendations.append("Try adding values to the column before processing")

    elif len(unique_values) == 1:
        problem_type = "uncertain"
        classification_type = None
        number_of_classes = None
        confidence = "low"
        classes = None
        errors.append("Target column has only one class")
        recommendations.append("Try choosing a different target column")      

    elif pd.api.types.is_numeric_dtype(y_clean):
        problem_type = "regression"
        classification_type = None
        number_of_classes = None
        confidence = "high"
        classes = None

    elif len(unique_values) == 2:
        problem_type = "classification"
        classification_type = "binary"
        number_of_classes = 2
        confidence = "high"   

    elif len(unique_values) > 2:
        problem_type = "classification"
        classification_type = "multiclass"
        number_of_classes = len(unique_values)
        confidence = "high"

    return {
        "target_column" : target_column,
        "missing_count" : missing_count,
        "problem_type" : problem_type,
        "classification_type" : classification_type,
        "classes" : classes,
        "number_of_classes" : number_of_classes,
        "confidence" : confidence,
        "errors" : errors,
        "warnings" : warnings,
        "recommendations" : recommendations

    }    
