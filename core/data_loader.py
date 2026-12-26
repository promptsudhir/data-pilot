# This part of my project is a validation file, here my pilot checks whether the uploaded file is in the correct format or not, is it empty or not etcc...after all the validation and checking it returns a pandas dataframe which we can use later in our project


import pandas as pd

class DatasetError(Exception):
    "base exception for data related errors"

class UnsupportedFormatError(DatasetError):
    "when uploaded file not supported"

class EmptyDatasetError(DatasetError):
    "for empty data or unstable values"

def load_dataset(file):

   # for data validation
    if isinstance(file, str):
        if not file.lower().endswith(".csv"):
            raise UnsupportedFormatError(
                "Only CSV files are supported."
            )

    elif hasattr(file, "name"):
        if not file.name.lower().endswith(".csv"):
            raise UnsupportedFormatError(
                "Only CSV files are supported."
            )

   # for reading the dataset
    try:
        try:
            df = pd.read_csv(file, encoding="utf-8")
        except UnicodeDecodeError:
            file.seek(0)
            df = pd.read_csv(file, encoding="latin-1")

    except pd.errors.EmptyDataError as e:
        raise EmptyDatasetError(
            "The uploaded file contains no readable data."
        ) from e

    except pd.errors.ParserError as e:
        raise DatasetError(
            "Unable to parse the CSV file. Check its structure."
        ) from e

    except OSError as e:
        raise DatasetError(
            "Unable to access the uploaded file."
        ) from e

    # for dataframe validation
    if df.empty:
        raise EmptyDatasetError(
            "The dataset contains no records."
        )

    if len(df.columns) == 0:
        raise EmptyDatasetError(
            "The dataset contains no columns."
        )

    if df.columns.isna().any() or any(
        str(column).strip() == "" for column in df.columns
    ):
        raise DatasetError(
            "The dataset contains missing or empty column names."
        )

    
    return df

