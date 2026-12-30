import pandas as pd

df = pd.read_csv("data/Superstore_ready.csv")

ids = [33, 77, 106, 199, 629, 630]
rows = df.loc[df["Row ID"].isin(ids), ["Row ID", "Product Name"]]

print(rows.to_string(index=False))