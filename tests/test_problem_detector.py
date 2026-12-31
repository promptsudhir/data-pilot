
import pandas as pd

from core.problem_detector import problem_detector


def test_regression_detection():
    y = pd.Series([25000, 30000, 45000, 50000, 60000])

    result = problem_detector(y, "Salary")

    assert result["target_column"] == "Salary"
    assert result["problem_type"] == "regression"
    assert result["classification_type"] is None
    assert result["classes"] is None
    assert result["number_of_classes"] is None
    assert result["confidence"] == "high"
    assert result["errors"] == []
    assert result["warnings"] == []


def test_binary_classification_detection():
    y = pd.Series(["Yes", "No", "Yes", "No", "Yes"])

    result = problem_detector(y, "Purchased")

    assert result["problem_type"] == "classification"
    assert result["classification_type"] == "binary"
    assert result["number_of_classes"] == 2
    assert set(result["classes"]) == {"Yes", "No"}
    assert result["confidence"] == "high"


def test_multiclass_classification_detection():
    y = pd.Series(["Low", "Medium", "High", "Low", "Medium"])

    result = problem_detector(y, "Risk")

    assert result["problem_type"] == "classification"
    assert result["classification_type"] == "multiclass"
    assert result["number_of_classes"] == 3
    assert set(result["classes"]) == {"Low", "Medium", "High"}
    assert result["confidence"] == "high"


def test_missing_values_in_target():
    y = pd.Series(["Yes", "No", None, "Yes", None])

    result = problem_detector(y, "Purchased")

    assert result["problem_type"] == "classification"
    assert result["missing_count"] == 2
    assert len(result["warnings"]) == 1
    assert "2 missing values" in result["warnings"][0]


def test_single_unique_value():
    y = pd.Series(["Yes", "Yes", "Yes", "Yes"])

    result = problem_detector(y, "Purchased")

    assert result["problem_type"] == "uncertain"
    assert result["classification_type"] is None
    assert result["number_of_classes"] is None
    assert result["classes"] is None
    assert len(result["errors"]) == 1
    assert len(result["recommendations"]) == 1


def test_all_missing_values():
    y = pd.Series([None, None, None, None])

    result = problem_detector(y, "Purchased")

    assert result["problem_type"] == "uncertain"
    assert result["missing_count"] == 4
    assert result["classes"] is None
    assert len(result["errors"]) == 1
    assert len(result["warnings"]) == 1


def test_empty_target():
    y = pd.Series([], dtype="object")

    result = problem_detector(y, "Purchased")

    assert result["problem_type"] == "uncertain"
    assert result["missing_count"] == 0
    assert result["classes"] is None
    assert len(result["errors"]) == 1


def test_original_target_is_not_modified():
    y = pd.Series(["Yes", "No", None, "Yes"])
    original_y = y.copy()

    problem_detector(y, "Purchased")

    pd.testing.assert_series_equal(y, original_y)
