import pandas as pd
from core.data_validator import dataset_size_check,duplicate_columns_check, constant_column_check,empty_columns_check, missing_values_check, target_column_check,validate_dataset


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


def test_missing_values_check():
    df = pd.DataFrame({
        "name" : ["sudhir" , "bob" , "tony"],
        "age" : [3,4,5],
        "score" : [56,None,None]
    }) 
    result = missing_values_check(df)
    assert result["warnings"] == ["score has missing values"]
    assert result["recommendations"] == ["Try adding values to score before processing"]
    assert result["missing_value_columns"] == ["score"]
    assert result["number_of_missing_values"] == {"score": 2}
    assert result["missing_percentage"] == {"score":2/3*100}


def test_target_column_missing_values_check():
    df = pd.DataFrame({
        "name" : ["sudhir", "bob" , "tony"],
        "age" : [23,45,67],
        "score" : [3,None,None]

    })

    result = target_column_check(df, target_column = "score")
    assert result["warnings"] == ["Target column has missing values"]


def test_target_column_constant_values_check():
    df = pd.DataFrame({
        "name" : ["sudhir", "bob" , "tony"],
        "age" : [23,45,67],
        "score" : [3,3,3]

    })

    result = target_column_check(df, target_column = "score")
    assert result["errors"] == ["Target column has constant values"]

def test_target_column_exists_check():
    df = pd.DataFrame({
            "name" : ["sudhir", "bob" , "tony"],
            "age" : [23,45,67]
        })

    result = target_column_check(df, target_column = "score")
    assert result["errors"] == ["Target column does not exist in the dataset"]



def test_dataset_size_zero_columns():
    df = pd.DataFrame(index=range(10))

    result = dataset_size_check(df)

    assert result["columns"] == 0
    assert result["errors"] == [
        "Dataset must contain atleast 2 columns."
    ]


def test_duplicate_columns_multiple_duplicates():
    df = pd.DataFrame(
        [[20, 30, 40, 50]],
        columns=["Age", "Score", "Age", "Score"]
    )

    result = duplicate_columns_check(df)

    assert result["duplicates"] == ["Age", "Score"]
    assert result["has_duplicates"] is True


def test_constant_column_all_missing():
    df = pd.DataFrame({
        "Age": [20, 21, 22],
        "Score": [None, None, None]
    })

    result = constant_column_check(df)

    assert result["constant_columns"] == []
    assert result["has_constant_columns"] is False


def test_constant_column_with_missing_values():
    df = pd.DataFrame({
        "Age": [20, 21, 22],
        "Score": [5, 5, None]
    })

    result = constant_column_check(df)

    assert result["constant_columns"] == ["Score"]
    assert result["has_constant_columns"] is True


def test_empty_columns_zero_rows():
    df = pd.DataFrame({
        "Age": [],
        "Score": []
    })

    result = empty_columns_check(df)

    assert result["empty_columns"] == []
    assert result["has_empty_columns"] is False


def test_missing_values_empty_dataset():
    df = pd.DataFrame({
        "Age": [],
        "Score": []
    })

    result = missing_values_check(df)

    assert result["missing_value_columns"] == []
    assert result["number_of_missing_values"] == {}
    assert result["missing_percentage"] == {}


def test_missing_values_no_missing_values():
    df = pd.DataFrame({
        "Age": [20, 21, 22],
        "Score": [50, 60, 70]
    })

    result = missing_values_check(df)

    assert result["missing_value_columns"] == []
    assert result["number_of_missing_values"] == {}
    assert result["missing_percentage"] == {}


def test_target_column_all_missing():
    df = pd.DataFrame({
        "Age": [20, 21, 22],
        "Score": [None, None, None]
    })

    result = target_column_check(df, "Score")

    assert result["exists"] is True
    assert result["has_missing_values"] is True
    assert result["is_constant"] is False
    assert result["warnings"] == [
        "Target column has missing values"
    ]
    assert result["errors"] == [
        "Target column has no usable values"
    ]


def test_target_column_constant_with_missing_values():
    df = pd.DataFrame({
        "Age": [20, 21, 22],
        "Score": [5, 5, None]
    })

    result = target_column_check(df, "Score")

    assert result["has_missing_values"] is True
    assert result["is_constant"] is True
    assert result["errors"] == [
        "Target column has constant values"
    ]


def test_validate_dataset_with_duplicate_columns():
    df = pd.DataFrame(
        [
            [20, 50, 30],
            [21, 60, 40],
            [22, 70, 50]
        ],
        columns=["Age", "Score", "Age"]
    )

    result = validate_dataset(df)

    assert "Duplicate columns found" in result["all_warnings"]
    assert result["details"]["duplicate_columns"]["has_duplicates"] is True
    assert result["details"]["duplicate_columns"]["columns"] == ["Age"]
