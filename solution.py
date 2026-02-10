import pandas


def add_virtual_column(df: pandas.DataFrame, role: str, new_column: str) -> pandas.DataFrame:
    try:
        label_one, label_two = role.split("+")
        label_three = new_column
        df[label_three] = df[label_one] + df[label_two]
        return df
    except Exception as e:
        return pandas.DataFrame([])


df = pandas.DataFrame([[1, 1]] * 2, columns=["label_one", "label_two"])
df_expected = pandas.DataFrame([[1, 1, 2]] * 2, columns=["label_one", "label_two", "label_three"])
df_result = add_virtual_column(df, "label_one+label_two", "label_three")

print("Result: ", df_result)
print("Expected: ", df_expected)