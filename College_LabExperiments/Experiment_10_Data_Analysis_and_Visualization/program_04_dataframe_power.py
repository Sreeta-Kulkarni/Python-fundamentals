import pandas as pd

data = {
    "x": [2, 3, 4, 5],
    "y": [1, 2, 3, 4]
}

df = pd.DataFrame(data)
df["x^y"] = df["x"] ** df["y"]

print(df)
