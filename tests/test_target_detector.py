import pandas as pd 
from core.target_detector import target_detector

def test_target_detector():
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