from core.data_loader import load_dataset
from core.data_validator import validate_dataset


df = load_dataset("data/raw/sample_dataset.csv")
print(validate_dataset(df,target_column="Tumor Size"))
print(validate_dataset(df,target_column="Tumor"))

