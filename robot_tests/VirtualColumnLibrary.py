import sys
import os
import importlib.util
import pandas as pd

project_root = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

solution_path = os.path.join(project_root, "solution.py")

spec = importlib.util.spec_from_file_location(
    "solution_local",
    solution_path
)

solution_local = importlib.util.module_from_spec(spec)
spec.loader.exec_module(solution_local)

add_virtual_column = solution_local.add_virtual_column


class VirtualColumnLibrary:

    def create_df(self, values, columns):
        import ast

        if isinstance(values, str):
            values = ast.literal_eval(values)

        if isinstance(columns, str):
            columns = ast.literal_eval(columns)

        return pd.DataFrame(values, columns=columns)

    def add_virtual(self, df, role, new_column):
        return add_virtual_column(df, role, new_column)

    def is_empty(self, df):
        return df.empty

    def column_values(self, df, column):
        return df[column].tolist()

    def column_order(self, df):
        return list(df.columns)

    def copy_df(self, df):
        return df.copy()

    def equals(self, df1, df2):
        return df1.equals(df2)