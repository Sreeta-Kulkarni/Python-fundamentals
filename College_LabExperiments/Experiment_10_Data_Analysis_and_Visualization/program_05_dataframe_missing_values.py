import pandas as pd
import numpy as np

data = {
    "Name": ["Sreeta", "Nikhil", "Saransh", "Mitali"],
    "Marks": [85, np.nan, 78, np.nan],
    "Age": [19, 20, np.nan, 21]
}

df = pd.DataFrame(data)
print("Original DataFrame:\n", df)

print("\nMissing values in each column:\n", df.isnull().sum())

df_filled = df.fillna(df.mean(numeric_only=True))
print("\nDataFrame after filling missing values with column mean:\n", df_filled)

df_dropped = df.dropna()
print("\nDataFrame after dropping rows with missing values:\n", df_dropped)
