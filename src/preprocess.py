import pandas as pd

df = pd.read_csv("data/loans.csv")
df = df.dropna()

df.to_csv("data/loans_clean.csv", index=False)