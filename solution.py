import pandas


###Temporary personal notes:

## Specify or assume missing requirements such as:
# should we handle division and order of operations or is this simple label1+label2 only?
# should this solution by one function only
#

##additional:
# Could use operator module to avoid the match-case statement,
#   but it would require more code and imports which can be overengineering for this task.
# import operator
# OPS = {
#     '+': operator.add,
#     '-': operator.sub,
#     '*': operator.mul,
#     '/': operator.truediv,
# }
# df[label_three_name] = OPS[operation](df[label_one_name], df[label_two_name])

# checked eval for this task but it can be dangerous if the input is not controlled,
#   simpler solution seems more appropriate here.

# checked regex for parsing the role but it can be less readable and more magical than the current solution


# #OPS = {
#     "+": lambda d: d[a] + d[b],
#     "-": lambda d: d[a] - d[b],
#     "*": lambda d: d[a] * d[b],
# }
#
# result = df.assign(**{new_col: OPS[operation](df)})

# consider:
#    a  b   c
# 0  a  b  ab


# check verification


def add_virtual_column(df: pandas.DataFrame, role: str, new_column: str) -> pandas.DataFrame:
    basic_operators = ["+", "-", "*"]  # , "/"]
    operation = None

    if df.empty and not role.strip():
        print("DataFrame is empty. Nothing to operate on.")
        return pandas.DataFrame([])
    if not isinstance(df, pandas.DataFrame) or not isinstance(role, str) or not isinstance(new_column, str):
        print("Invalid input types. Expected: DataFrame, str, str.")
        return pandas.DataFrame([])

    matches = [op for op in basic_operators if role.count(op) == 1]
    if len(matches) != 1:
        print("Role should contain exactly one operator. Supported operators are: +, -, *.")
        return pandas.DataFrame([])
    operation = matches[0]


    parsed_role = role.replace(" ", "").split(operation)  # space char is ignored
    if len(parsed_role) != 2:
        print("(Assumed) Role should contain exactly two labels and one operator. Example: 'label_one + label_two'.")
        return pandas.DataFrame([])

    label_one_name, label_two_name = parsed_role
    label_three_name = new_column.replace(" ", "")
    # not sure if 3rd label should be verbose, assuming that it should be consistent with the other two

    if not _verify_labels_and_values(df, label_one_name, label_two_name, label_three_name):
        print("Invalid name or contents of columns. \n"
              "Column names should be unique, non-empty (non-Nan too), contain only letters and underscores, \n"
                "and the columns should contain numeric data.")
        return pandas.DataFrame([])

    match operation:  # amount of necessary and possible operations is small,
        # so match-case seems more readable and maintainable than a dict of lambdas or eval
        case "+":
            return df.assign(**{label_three_name: df[label_one_name] + df[label_two_name]})
        case "-":
            return df.assign(**{label_three_name: df[label_one_name] - df[label_two_name]})
        case "*":
            return df.assign(**{label_three_name: df[label_one_name] * df[label_two_name]})
        # case "/":
        # return df.assign(label_three=df[label_one_name] / df[label_two_name])
        case _:
            print("Unsupported operator. Supported operators are: +, -, *.")
            return pandas.DataFrame([])


def _is_valid_column_name(name: str) -> bool:
    return bool(name) and all(character.isalpha() or character == "_" for character in name)


def _verify_labels_and_values(df: pandas.DataFrame, label_one_name: str, label_two_name: str,
                              label_three_name: str) -> bool:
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

    # if this task should be scaled up to support more operations and more complex roles,
    # it would require replacing operator finding with a stack that can handle order of operations and parentheses,
    # and replacing the match-case with a more flexible solution such as eval (depends on data source) / ast.parse()
    # or a custom expression parser.

    # Since requirements leave a lot of room for assumptions, and task is junior-level
    # I went with a simpler solution that is more appropriate for the current scope.

    # Then it also would make sense to change helpers into a class that can handle more complex validation.

