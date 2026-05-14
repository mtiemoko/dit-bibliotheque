import pandas as pd
import pickle
from sklearn.neighbors import NearestNeighbors

df = pd.read_csv("data/loans_clean.csv")

model = NearestNeighbors()
model.fit(df[["user_id", "book_id", "rating"]])

with open("models/model.pkl", "wb") as f:
    pickle.dump(model, f)