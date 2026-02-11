"""
Virtual Column Addition Module

Provides functionality to add computed virtual columns to pandas DataFrames
based on simple arithmetic expressions.

Author: Łukasz Rotko
Date: 11.02.2026
"""
import pandas


def add_virtual_column(df: pandas.DataFrame, role: str, new_column: str) -> pandas.DataFrame:
    """
    Add a virtual (computed) column to a DataFrame based on an arithmetic expression.

    Takes two existing columns and applies a basic arithmetic operation (+, -, *)
    to create a new column. Only binary operations between two columns are supported.

    Args:
        df: Source DataFrame containing the columns referenced in role.
        role: Arithmetic expression defining the computation.
              Format: "column_one <operator> column_two"
              Example: "quantity * price", "label_one + label_two"
        new_column: Name for the resulting computed column.

    Returns:
        New DataFrame with the computed column appended.
        Returns empty DataFrame if validation fails.

    Validation:
        - Column names must contain only letters and underscores (no digits, spaces, special chars).
        - Both operand columns must exist in df and contain numeric, non-NaN data.
        - new_column must not already exist in df.
        - Role must contain exactly one supported operator (+, -, *) and two column references.

    Design decisions:
        - Spaces are stripped from role and new_column for flexibility.
          E.g., "label three" becomes "labelthree".
        - Division (/) intentionally excluded due to lack of requirements for it
         also would require division-by-zero handling.
        - Print statements used for error feedback; consider replacing with logging
          or exceptions in production.
        - Match-case used over operator dict/eval for readability at this scope.
          For complex expressions (order of operations, parentheses), consider
          ast.parse() or a custom expression parser. eval() is avoided for security reasons.

    Example:
        >>> df = pd.DataFrame([[1, 2]], columns=["label_one", "label_two"])
        >>> expected = pd.DataFrame([[1, 2, 3]], columns=["label_one", "label_two", "label_three"])
        >>> result = add_virtual_column(df, "label_one + label_two", "label_three")
        >>> result.equals(expected)
        True
    """
    basic_operators = ["+", "-", "*"]

    if not isinstance(df, pandas.DataFrame) or not isinstance(role, str) or not isinstance(new_column, str):
        # print("Invalid input types. Expected: DataFrame, str, str.")
        return pandas.DataFrame([])

    if df.empty or not role.strip():
        # print("DataFrame is empty. Nothing to operate on.")
        return pandas.DataFrame([])

    matches = [op for op in basic_operators if role.count(op) == 1]
    if len(matches) != 1:
        # print("Role should contain exactly one operator. Supported operators are: +, -, *.")
        return pandas.DataFrame([])
    operation = matches[0]

    parsed_role = role.replace(" ", "").split(operation)  # space char is ignored
    if len(parsed_role) != 2:
        # print("(Assumed) Role should contain exactly two labels and one operator. Example: 'label_one + label_two'.")
        return pandas.DataFrame([])

    label_one_name, label_two_name = parsed_role
    label_three_name = new_column.replace(" ", "")

    if not _verify_labels_and_values(df, label_one_name, label_two_name, label_three_name):
        # print("Invalid name or contents of columns. \nColumn names should be unique, non-empty (non-Nan too), contain only letters and underscores, \n and the columns should contain numeric data.")
        return pandas.DataFrame([])

    match operation:
        case "+":
            return df.assign(**{label_three_name: df[label_one_name] + df[label_two_name]})
        case "-":
            return df.assign(**{label_three_name: df[label_one_name] - df[label_two_name]})
        case "*":
            return df.assign(**{label_three_name: df[label_one_name] * df[label_two_name]})
        case _:
            # print("Unsupported operator. Supported operators are: +, -, *.")
            return pandas.DataFrame([])


def _is_valid_column_name(name: str) -> bool:
    """
    Check if a column name is not empty and contains only letters and underscores.

    Args:
        name: Column name to validate.

    Returns:
        True if name is non-empty and contains only letters (a-z, A-Z, unicode)
        and underscores. False otherwise.

    Note:
        Python's isalpha() accepts unicode letters (e.g., "café").
    """
    return bool(name) and all(character.isalpha() or character == "_" for character in name)


def _verify_labels_and_values(df: pandas.DataFrame, label_one_name: str, label_two_name: str,
                              label_three_name: str) -> bool:
    """
    Validate column names and data for the virtual column operation.

    Args:
        df: Source DataFrame.
        label_one_name: First operand column name.
        label_two_name: Second operand column name.
        label_three_name: Target column name for the result.

    Returns:
        True if all validations pass:
        - label_one_name and label_two_name exist in df
        - label_three_name does NOT exist in df (no overwriting)
        - All three names pass _is_valid_column_name()
        - Both operand columns contain numeric data (no strings)
        - Both operand columns contain no NaN/None values
    """
    return (label_one_name in df.columns and
            label_two_name in df.columns and
            label_three_name not in df.columns and
            _is_valid_column_name(label_one_name) and
            _is_valid_column_name(label_two_name) and
            _is_valid_column_name(label_three_name) and
            pandas.api.types.is_numeric_dtype(df[label_one_name]) and
            pandas.api.types.is_numeric_dtype(df[label_two_name]) and
            not df[label_one_name].isna().any() and
            not df[label_two_name].isna().any())


