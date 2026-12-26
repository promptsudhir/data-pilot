from core.data_loader import load_dataset
from core.data_profiler import profile_dataset

df = load_dataset("data/raw/sample_dataset.csv")
print(profile_dataset(df))