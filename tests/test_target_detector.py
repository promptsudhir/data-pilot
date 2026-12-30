import pandas as pd 
from core.target_detector import target_detector

def test_target_detector_normal():
    df = pd.DataFrame({
        "age" : [34,21,10],
        "income" : [50,20,10],
        "purchased" : [1,1,0]
    
    })

    result = target_detector(df, target_column = "purchased")
    assert result["target_column"] == "purchased"
    assert result["errors"] == []
    assert result["X"].columns.tolist() == ["age", "income"]
    assert result["y"].tolist() == [1,1,0]
    assert result["warnings"] == []
    assert result["missing_count"] == 0
    assert result["has_missing_values"] is False


def test_target_detector_invalid_target():
    df = pd.DataFrame({
              "age" : [34,21,10],
              "income" : [50,20,10],
              "purchased" : [1,1,0]
    })  

    result = target_detector(df, target_column = "name")
    assert result["target_column"] == "name"
    assert result["errors"] == ["Target column does not exist in the dataset"]  

def test_target_detector_missing_target_values():
    df = pd.DataFrame({
                  "age" : [34,21,10],
                  "income" : [50,20,10],
                  "purchased" : [1,None,None]
    })

    result = target_detector(df, target_column = "purchased")
    assert result["target_column"] == "purchased"
    assert result["warnings"] == ["purchased column has missing values"]
    assert result["missing_count"] == 2
    assert result["has_missing_values"] is True

def test_target_detector_only_target_column():
    df = pd.DataFrame({
                    
        "purchased" : [1,2,3]
    })

    result = target_detector(df, target_column= "purchased")
    assert result["errors"] == ["Dataset has no other columns except purchased"]
    assert result["target_column"] == "purchased"
    assert result["X"].columns.tolist() == []
    assert result["y"].tolist() == [1,2,3]

    