# Experiment 10: Data Analysis and Visualization

## Aim
To understand and apply Python libraries — NumPy, Pandas, and Matplotlib —
for data analysis and visualization. Tasks include array operations and
summation, row/column-wise sums and finding the second maximum, matrix
multiplication, applying element-wise power operations on DataFrame columns,
handling missing values in a DataFrame, and creating line, bar, and pie
charts to visualize data.

## Theory
**NumPy** provides the `ndarray` object for fast numerical computation on
arrays and matrices — supporting element-wise operations, aggregation
(`sum`, `sort`), and linear algebra operations like matrix multiplication
(`np.dot`).

**Pandas** provides the `DataFrame`, a labeled 2D table structure for
working with real-world, often incomplete data. Missing values (`NaN`) can
be detected with `isnull()`, filled with a strategy such as the column mean
(`fillna`), or removed entirely (`dropna`).

**Matplotlib** is used to visualize data trends and comparisons:
- **Line chart** — shows how a value changes over a continuous variable
  (e.g. temperature over days).
- **Bar chart** — compares values across categories (e.g. marks per
  subject).
- **Pie chart** — shows proportional distribution of a whole (e.g. how a
  day's hours are split).

## Programs

| # | Program | File |
|---|---------|------|
| 1 | Sum of NumPy array elements | `program_01_numpy_array_sum.py` |
| 2 | Row/column sums and second maximum of a matrix | `program_02_row_col_sum_second_max.py` |
| 3 | Matrix multiplication using NumPy | `program_03_matrix_multiplication.py` |
| 4 | Element-wise power operation on DataFrame columns | `program_04_dataframe_power.py` |
| 5 | Detect, fill, and drop missing values in a DataFrame | `program_05_dataframe_missing_values.py` |
| 6 | Line, bar, and pie chart visualizations with Matplotlib | `program_06_matplotlib_visualizations.py` |

## Sample Output

```
Sum of each row: [ 6 15 24]
Sum of each column: [12 15 18]
Second max: 8
```

```
      Name  Marks   Age
0   Sreeta   85.0  19.0
1   Nikhil    NaN  20.0
2  Saransh   78.0   NaN
3   Mitali    NaN  21.0

Missing values in each column:
 Name     0
Marks    2
Age      1
dtype: int64
```

## Learning Outcomes
- Perform numerical operations on arrays and matrices using NumPy.
- Understand and apply matrix multiplication.
- Use Pandas DataFrames to organize and manipulate tabular data.
- Detect and handle missing values in a dataset.
- Visualize data using line, bar, and pie charts with Matplotlib.
