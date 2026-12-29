from core.data_loader import load_dataset
from core.data_validator import validate_dataset


df = load_dataset("data/raw/datapilot_validation_test.csv")
print(validate_dataset(df,target_column="Purchased"))


