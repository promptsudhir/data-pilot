from core.data_loader import load_dataset
from core.data_profiler import dataset_overview,column_information,duplicate_summary,numerical_statistics,categorial_statistics

df = load_dataset("data/raw/sample_dataset.csv")
print(dataset_overview(df))
print(column_information(df))
print(duplicate_summary(df))
print(numerical_statistics(df))
print(categorial_statistics(df))