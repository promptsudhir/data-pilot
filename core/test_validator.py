from core.data_loader import load_dataset
from core.data_validator import dataset_size_check, duplicate_columns_check,empty_columns_check,constant_column_check,missing_values_check,target_column_check


df = load_dataset("data/raw/sample_dataset.csv")
print(dataset_size_check(df))
print(duplicate_columns_check(df))
print(constant_column_check(df))
print(empty_columns_check(df))
print(missing_values_check(df))
print(target_column_check(df,target_column="Date"))