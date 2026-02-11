# Recruitment Task — Cloudfide

Junior Data Engineer recruitment task: Virtual columns in pandas DataFrames.

## Task

Implement `add_virtual_column()` — a function that adds a computed column to a DataFrame based on an arithmetic expression.

```python
>>> df = pd.DataFrame({'quantity': [10, 3], 'price': [10, 1]})
>>> result = add_virtual_column(df, "quantity * price", "total")
>>> print(result['total'].tolist())
[100, 3]
```

## Requirements

- Python 3.10+
- pandas ~3.0.0

## Setup

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate

pip install -r requirements.txt
```

## Usage

```python
import pandas as pd
from solution import add_virtual_column

df = pd.DataFrame([[1, 2]], columns=["a", "b"])
result = add_virtual_column(df, "a + b", "c")
```

### Supported operators
- Addition: `+`
- Subtraction: `-`
- Multiplication: `*`

### Validation rules
- Column names: letters and underscores only
- Operand columns must exist and contain numeric, non-NaN data
- New column must not already exist

Returns empty DataFrame on validation failure.

## Running Tests

```bash
# Using pytest
python -m pytest Tests/

# Or run directly
python Tests/Test_recruitment_task.py
python Tests/Test_recruitment_task_custom.py
```

## Author

Łukasz Rotko

11.02.2026
