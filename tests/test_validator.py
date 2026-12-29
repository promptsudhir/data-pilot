import pandas as pd
from core.data_validator import dataset_size_check,duplicate_columns_check, constant_column_check,empty_columns_check


def test_dataset_size_check_normal():
    df = pd.DataFrame({
    "Name": ["Alex"] * 120,
    "Age": [22] * 120,
    "Score": [85] * 120
    })
    result = dataset_size_check(df)
    assert result["warnings"] == []
    assert result["errors"] == []

def test_dataset_size_check_small():
    df = pd.DataFrame({
        "Name": ["Alex"] * 50,
        "Age": [22] * 50,
        "Score": [85] * 50
    })

    result = dataset_size_check(df)
    assert result["warnings"] == ["This dataset has few records."]


def test_dataset_size_check_empty():
    df = pd.DataFrame({
        "name" : [],
        "age" : [],
        "score" : []

    })
    result = dataset_size_check(df)

    assert result["errors"] == ["This dataset has no records."]

def test_dataset_size_check_one_column():
    df = pd.DataFrame({
        "name" :[ "alice"] * 120,

    })
    result = dataset_size_check(df)

    assert result["errors"] == ["Dataset must contain atleast 2 columns."]

def test_duplicate_columns_check():

    df = pd.DataFrame(
       [
         ["sudhir" , "s" , " d"],
         [23,34,5],
         ["tony" , "bony" , "pilo"]
       ],
        columns = ["name" , "age" , "name"]

 )
    result = duplicate_columns_check(df)
    assert result["warnings"] == ["Duplicate columns found"]
    assert result["recommendations"] == ["Try removing the duplicate columns"]


def test_constant_column_check():
    df = pd.DataFrame({
        "name" : ["sudhir" , "tony" , "bob"],
        "age" : [3,3,3],
        "score" : [4,56,5]
    })

    result = constant_column_check(df)
    assert result["warnings"] == ["age has constant values"]
    assert result["recommendations"] == ["Try removing age before processing"]

def test_empty_columns_check():
    df = pd.DataFrame({
        "name" : [None,None,None],
        "age" : [3,4,5],
        "score" : [45,56,76]
    })

    result = empty_columns_check(df)
    assert result["warnings"] == ["name has NO values"]
    assert result["recommendations"] == ["Try adding values or remove the column name"]