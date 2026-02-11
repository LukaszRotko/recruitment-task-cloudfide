import numpy as np
import pandas as pd
from solution import add_virtual_column


# =========================
# 1. COLUMN NAME VALIDATION
# =========================

def test_digits_in_column_names():
    df = pd.DataFrame([[1, 2]], columns=["label1", "label_two"])
    assert add_virtual_column(df, "label1 + label_two", "label_three").empty


def test_empty_new_column_name():
    df = pd.DataFrame([[1, 2]], columns=["label_one", "label_two"])
    assert add_virtual_column(df, "label_one + label_two", "").empty


def test_space_in_column_name():
    df = pd.DataFrame([[1, 2]], columns=["label one", "label_two"])
    assert add_virtual_column(df, "label one + label_two", "label_three").empty


# =========================
# 2. ROLE PARSING EDGE CASES
# =========================

def test_multiple_operators():
    df = pd.DataFrame([[1, 2, 3]], columns=["a", "b", "c"])
    assert add_virtual_column(df, "a + b + c", "d").empty


def test_missing_operator():
    df = pd.DataFrame([[1, 2]], columns=["a", "b"])
    assert add_virtual_column(df, "a b", "c").empty


def test_operator_at_start_or_end():
    df = pd.DataFrame([[1, 2]], columns=["a", "b"])
    assert add_virtual_column(df, "+ a b", "c").empty
    assert add_virtual_column(df, "a b +", "c").empty


def test_invalid_operator():
    df = pd.DataFrame([[1, 2]], columns=["a", "b"])
    assert add_virtual_column(df, "a / b", "c").empty


def test_special_characters_in_role():
    df = pd.DataFrame([[1, 2]], columns=["a", "b"])
    assert add_virtual_column(df, "a & b", "c").empty
    assert add_virtual_column(df, "a \\ b", "c").empty


# =========================
# 3. MISSING COLUMNS
# =========================

def test_one_column_missing():
    df = pd.DataFrame([[1]], columns=["a"])
    assert add_virtual_column(df, "a + b", "c").empty


def test_both_columns_missing():
    df = pd.DataFrame([[1]], columns=["a"])
    assert add_virtual_column(df, "x + y", "z").empty


# =========================
# 4. DATA TYPE EDGE CASES
# =========================

def test_string_columns():
    df = pd.DataFrame([["a", "b"]], columns=["a", "b"])
    assert add_virtual_column(df, "a + b", "c").empty


def test_mixed_types():
    df = pd.DataFrame([[1, "x"]], columns=["a", "b"])
    assert add_virtual_column(df, "a + b", "c").empty


def test_nan_values():
    df = pd.DataFrame([[1, np.nan]], columns=["a", "b"])
    result = add_virtual_column(df, "a + b", "c")
    assert result.empty


def test_none_values():
    df = pd.DataFrame([[1, None]], columns=["a", "b"])
    result = add_virtual_column(df, "a + b", "c")
    assert result.empty


# =========================
# 5. DATAFRAME CONTRACT
# =========================

def test_input_df_not_mutated():
    df = pd.DataFrame([[1, 2]], columns=["a", "b"])
    df_copy = df.copy()
    add_virtual_column(df, "a + b", "c")
    assert df.equals(df_copy)


def test_column_order():
    df = pd.DataFrame([[1, 2]], columns=["a", "b"])
    result = add_virtual_column(df, "a + b", "c")
    assert list(result.columns) == ["a", "b", "c"]


def test_overwrite_existing_column():
    df = pd.DataFrame([[1, 2]], columns=["a", "b"])
    assert add_virtual_column(df, "a + b", "a").empty


# =========================
# 6. STRUCTURAL EDGE CASES
# =========================

def test_empty_dataframe():
    df = pd.DataFrame(columns=["a", "b"])
    assert add_virtual_column(df, "a + b", "c").empty


def test_single_column_dataframe():
    df = pd.DataFrame([[1]], columns=["a"])
    result = add_virtual_column(df, "a + a", "b")
    assert result["b"].iloc[0] == 2


# =========================
# 7. SPACING / FORMATTING
# =========================

def test_weird_spacing():
    df = pd.DataFrame([[1, 2]], columns=["a", "b"])
    result = add_virtual_column(df, "   a    +    b   ", "c")
    assert result["c"].iloc[0] == 3


# =========================
# 8. EMPTY/EDGE ROLE INPUTS
# =========================

def test_empty_role():
    df = pd.DataFrame([[1, 2]], columns=["a", "b"])
    assert add_virtual_column(df, "", "c").empty


def test_whitespace_only_role():
    df = pd.DataFrame([[1, 2]], columns=["a", "b"])
    assert add_virtual_column(df, "   ", "c").empty


def test_operator_only_role():
    df = pd.DataFrame([[1, 2]], columns=["a", "b"])
    assert add_virtual_column(df, "+", "c").empty
    assert add_virtual_column(df, " + ", "c").empty


# =========================
# 9. NUMERIC EDGE CASES
# =========================

def test_negative_numbers():
    df = pd.DataFrame([[-5, 3]], columns=["a", "b"])
    result = add_virtual_column(df, "a + b", "c")
    assert result["c"].iloc[0] == -2


def test_float_values():
    df = pd.DataFrame([[1.5, 2.5]], columns=["a", "b"])
    result = add_virtual_column(df, "a + b", "c")
    assert result["c"].iloc[0] == 4.0


# =========================
# 10. UNICODE AND DUPLICATES
# =========================

def test_unicode_column_names():
    df = pd.DataFrame([[1, 2]], columns=["café", "b"])
    # Depending on intended behavior: either should work or should fail
    # assert add_virtual_column(df, "café + b", "c").empty  # strict ASCII
    result = add_virtual_column(df, "café + b", "c")  # if unicode allowed
    assert not result.empty and result["c"].iloc[0] == 3


def test_duplicate_column_names_in_df():
    df = pd.DataFrame([[1, 2]], columns=["a", "a"])
    result = add_virtual_column(df, "a + a", "b")
    # Behavior undefined
    assert result.empty


# =========================
# OPTIONAL MANUAL RUNNER
# =========================

def run_all_tests():
    for name, func in globals().items():
        if name.startswith("test_") and callable(func):
            func()
    print("All tests passed!")


if __name__ == "__main__":
    run_all_tests()
