from core.data_validator import dataset_size_check, duplicate_columns_check
from core.data_loader import load_dataset

df = load_dataset("data/raw/sample_dataset.csv")
print(dataset_size_check(df))
print(duplicate_columns_check(df))