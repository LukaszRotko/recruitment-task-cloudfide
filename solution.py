import pandas


###Temporary personal notes:

## Specify or assume missing requirements such as:
# should we handle division and order of operations or is this simple label1+label2 only?
# should this solution by one funcion only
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

# cheked regex for parsing the role but it can be less readable and more magical than the current solution


def _is_valid_column_name(name: str) -> bool:
    return bool(name) and all(character.isalpha() or character == "_" for character in name)


def add_virtual_column(df: pandas.DataFrame, role: str, new_column: str) -> pandas.DataFrame:
    basic_operators = ["+", "-", "*", "/"]

    operation = None

    for operator in basic_operators:
        if operator in role:
            operation = operator
            break
    if operation is None:
        return pandas.DataFrame([])

    try:
        label_one_name, label_two_name = role.replace(" ", "").split(operation)  # space char is ignored
        label_three_name = new_column.replace(" ", "")

        if (not _is_valid_column_name(label_one_name) or
                not _is_valid_column_name(label_two_name) or
                not _is_valid_column_name(label_three_name) or
                label_one_name not in df.columns or
                label_two_name not in df.columns):
            return pandas.DataFrame([])

        match operation:
            case "+":
                return df.assign(label_three=df[label_one_name] + df[label_two_name])
            case "-":
                return df.assign(label_three=df[label_one_name] - df[label_two_name])
            case "*":
                return df.assign(label_three=df[label_one_name] * df[label_two_name])
            case "/":
                return df.assign(label_three=df[label_one_name] / df[label_two_name])
            case _:
                return pandas.DataFrame([])

    except Exception as e:
        print("Error:", e)
        return pandas.DataFrame([])
